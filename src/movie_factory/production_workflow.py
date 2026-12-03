"""Staged workflow controller. No model, shell, render or network dispatch.

Enforces transitions through this API, not arbitrary chat/filesystem operations.
Tickets separate stage submissions; they are not an OS sandbox. Semantic review
claims remain fallible. A live adapter must restrict controller/database access.
"""
from __future__ import annotations

import argparse
from contextlib import closing, contextmanager
from datetime import datetime, timezone
import json
import math
from pathlib import Path
import secrets
import sqlite3

from . import production_knowledge as pk
from . import review_control as rc
from . import retrospective as retro


class Blocked(ValueError):
    pass


ROUTES = {'production', 'show', 'research', 'plan', 'operations', 'engineering'}
ROLES = {'faithful_motion', 'directional_design', 'accepted_quality',
         'exact_asset', 'negative_control', 'source_evidence'}
STAGES = {'BRIEFING': 'planner', 'EXECUTING': 'builder', 'REVIEWING': 'reviewer',
          'EVIDENCE_NEEDED': 'reviewer'}
READY = {'READY_FOR_DIRECTOR', 'READY_FOR_DIRECTOR_AV', 'COMPLETE'}


def stage_actor(state):
    if state['stage'] == 'BRIEFING' and state.get('planning_step') == 'CHALLENGING':
        return 'reviewer'
    return STAGES.get(state['stage'])


def require(value, message):
    if not value:
        raise Blocked(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def rows(items):
    try:
        return rc.unique(items)
    except (ValueError, TypeError, KeyError) as e:
        raise Blocked('INVALID_ROWS') from e


def bindings(root, items):
    require(isinstance(items, dict) and items, 'MISSING_BINDINGS')
    for item in items.values():
        rc.binding(root, item)


def validate_brief(root, brief, route, mode='offline'):
    from . import expert_planning as ep
    require(brief.get('schema') == 1 and brief.get('route') == route, 'BRIEF_ROUTE')
    for field in ('intent', 'audience_result', 'strategy', 'early_proof', 'scope', 'exclusions'):
        require(nonempty(brief.get(field)), 'MISSING_BRIEF:' + field)
    require(brief.get('open_decisions') == [], 'DIRECTOR_DECISION_REQUIRED')
    require(mode in {'offline', 'frozen_evidence', 'local_native'}, 'LIVE_DRIVER_NOT_QUALIFIED')
    require(brief.get('offline_only') is (mode == 'offline'), 'WORKFLOW_MODE_MISMATCH')
    if mode == 'frozen_evidence':
        require(brief.get('frozen_evidence_only') is True, 'FROZEN_EVIDENCE_REQUIRED')
    require(brief.get('protected'), 'PROTECTED_SCOPE_REQUIRED')
    bindings(root, brief['source_bindings'])
    task = pk.read_json(root, brief['knowledge_task'])
    require(brief['knowledge_task'] in {b['path'] for b in brief['source_bindings'].values()},
            'UNBOUND_KNOWLEDGE_TASK')
    fresh = pk.task_packet(root, task)
    require(fresh['dispatch_ready'] and fresh['packet_digest'] == brief['knowledge_digest'],
            'STALE_OR_BLOCKED_KNOWLEDGE')
    reqs = rows(brief['requirements'])
    mapping = brief['knowledge_mapping']
    require(set(mapping) == {r['id'] for r in fresh['obligations']}, 'KNOWLEDGE_COVERAGE')
    for item in mapping.values():
        require(nonempty(item.get('reason')) and item.get('requirements') and
                set(item['requirements']) <= set(reqs), 'KNOWLEDGE_APPLICATION')
    for r in reqs.values():
        require(nonempty(r.get('criterion')) and r.get('modes') and
                set(r['modes']) <= rc.MODES, 'INVALID_REQUIREMENT')
        require(type(r.get('director_av')) is bool, 'UNDECLARED_REVIEW_OWNER')
        if r['director_av']:
            require(set(r['modes']) <= {'direct_motion', 'direct_audio'}, 'VISIBLE_FAILURE_NOT_HUMAN_AV')
        else:
            require(all(brief['capabilities'].get(m) is True for m in r['modes']),
                    'UNAVAILABLE_AGENT_REVIEW')
    require(any(not r['director_av'] for r in reqs.values()), 'NO_AGENT_CHECKS')
    references = rows(brief['references'])
    for ref in references.values():
        require(ref.get('role') in ROLES, 'REFERENCE_ROLE')
        rc.binding(root, ref['binding'])
        for field in ('authority', 'scope', 'fidelity', 'allowed_variation', 'not_authority'):
            require(nonempty(ref.get(field)), 'REFERENCE_CONTRACT:' + field)
        aspects = rows(ref['aspects'])
        for aspect in aspects.values():
            require(nonempty(aspect.get('instruction')) and aspect.get('requirements') and
                    set(aspect['requirements']) <= set(reqs), 'REFERENCE_ASPECT_COVERAGE')
            require(len({reqs[k]['director_av'] for k in aspect['requirements']}) == 1,
                    'REFERENCE_ASPECT_MIXED_OWNERS_SPLIT')
        if ref['role'] == 'faithful_motion':
            interval = ref.get('time_range_seconds')
            require(isinstance(interval, list) and len(interval) == 2 and
                    all(type(x) in {int, float} and math.isfinite(x) for x in interval) and
                    0 <= interval[0] < interval[1], 'MOTION_REFERENCE_RANGE')
    require(set(brief['reference_plan']) == set(references), 'PLANNING_REFERENCE_COVERAGE')
    for rid, application in brief['reference_plan'].items():
        require(application.get('reference_digest') == pk.digest(references[rid]) and
                nonempty(application.get('application')), 'PLANNING_REFERENCE_ROLE_LOST')
    from . import reference_readiness as rr
    rr.brief(root, brief, required=mode == 'local_native')
    if mode == 'local_native' and brief.get('work_unit'):
        require(brief['work_unit'].get('version') == 2, 'NATIVE_UNIT_SCOPE_CONTRACT386_REQUIRED')
    ep.validate(brief)
    from . import production_contracts as pc
    pc.validate(root, brief, required=mode == 'local_native')
    if mode == 'local_native':
        from . import reference_staging527 as staging
        staging.contract(root, brief)
    # Engine changes invalidate old agreements even if the input media is identical.
    return pk.digest({'brief': brief, 'controller': pk.file_hash(Path(__file__)),
                      'expert_planning': pk.file_hash(Path(ep.__file__)),
                      'review': pk.file_hash(Path(rc.__file__))})


def review_result(root, brief, candidate, review, fingerprint):
    from . import expert_planning as ep
    require(review.get('fingerprint') == fingerprint, 'STALE_REVIEW')
    require(review.get('candidate_digest') == pk.digest(candidate), 'WRONG_CANDIDATE')
    checks = rows(review['checks'])
    reqs = rows(brief['requirements'])
    require(set(checks) == set(reqs), 'CHECK_COVERAGE')
    evidence = review.get('evidence', {})
    bindings(root, {k: e['binding'] for k, e in evidence.items()})
    for e in evidence.values():
        require(e.get('mode') in rc.MODES and brief['capabilities'].get(e['mode']) is True,
                'UNAVAILABLE_EVIDENCE_MODE')
        require(e.get('candidate_digest') == pk.digest(candidate) and
                nonempty(e.get('scope')), 'UNBOUND_EVIDENCE')
    failures, pending, missing = [], [], []
    for rid, req in reqs.items():
        check = checks[rid]
        require(check.get('status') in {'PASS', 'FAIL', 'NOT_RUN'}, 'INVALID_VERDICT')
        require(nonempty(check.get('observation')) and nonempty(check.get('comparison')),
                'MISSING_OBSERVATION')
        ev = check.get('evidence', [])
        require(isinstance(ev, list) and set(ev) <= set(evidence), 'UNKNOWN_EVIDENCE')
        if req['director_av']:
            require(check['status'] != 'PASS', 'DIRECTOR_AV_CANNOT_BE_SELF_PASSED')
            (failures if check['status'] == 'FAIL' else pending).append(rid)
        else:
            if check['status'] == 'NOT_RUN':
                missing.append(rid)
                continue
            require(ev, 'MISSING_AGENT_EVIDENCE')
            require(set(req['modes']) <= {evidence[k]['mode'] for k in ev}, 'WRONG_EVIDENCE_MODE')
            if check['status'] == 'FAIL':
                failures.append(rid)
    refs = rows(brief['references'])
    uses = review['reference_checks']
    require(set(uses) == set(refs), 'REVIEW_REFERENCE_COVERAGE')
    for rid, ref in refs.items():
        if ref['role'] == 'negative_control' and ref['binding']['sha256'] in {
                b['sha256'] for b in candidate['artifacts'].values()}:
            failures.append('KNOWN_REJECTED_ARTIFACT:' + rid)
        use = uses[rid]
        require(use.get('reference_digest') == pk.digest(ref), 'REFERENCE_ROLE_CHANGED')
        require(nonempty(use.get('observation')) and nonempty(use.get('comparison')),
                'REFERENCE_COMPARISON_REQUIRED')
        require(use.get('evidence') and set(use['evidence']) <= set(evidence), 'REFERENCE_EVIDENCE')
        aspects = rows(use['aspects'])
        require(set(aspects) == set(rows(ref['aspects'])), 'REFERENCE_ASPECT_REVIEW')
        for aspect in aspects.values():
            require(aspect.get('status') in {'PASS', 'FAIL', 'NOT_RUN'} and
                    nonempty(aspect.get('observation')), 'REFERENCE_ASPECT_VERDICT')
            linked = rows(ref['aspects'])[aspect['id']]['requirements']
            if all(reqs[k]['director_av'] for k in linked):
                require(aspect['status'] != 'PASS', 'REFERENCE_AV_CANNOT_BE_SELF_PASSED')
                (pending if aspect['status'] == 'NOT_RUN' else failures).append('reference:' + rid + ':' + aspect['id'])
                continue
            if aspect['status'] == 'NOT_RUN':
                missing.append('reference:' + rid + ':' + aspect['id'])
            elif aspect['status'] == 'FAIL':
                failures.append('reference:' + rid + ':' + aspect['id'])
            else:
                needed = {m for k in linked for m in reqs[k]['modes']}
                require(needed <= {evidence[k]['mode'] for k in use['evidence']}, 'REFERENCE_WRONG_EVIDENCE_MODE')
    for field in ('audience_read', 'strongest_counterexample', 'adjacent_review'):
        require(nonempty(review.get(field)), 'MISSING_REVIEW:' + field)
    require(isinstance(review.get('open_visible_defects'), list), 'DEFECT_INVENTORY_REQUIRED')
    failures += ['visible:' + d for d in review['open_visible_defects']]
    intent_failures, intent_missing, gaps = ep.review_intent(brief, review, evidence)
    failures += intent_failures + ['planning:' + g for g in gaps]
    missing += intent_missing
    from . import reference_readiness as rr
    ref_fail, ref_missing = rr.review(brief, review, evidence)
    failures += ref_fail
    missing += ref_missing
    from . import production_contracts as pc
    typed_fail, typed_missing, _ = pc.review(root, brief, candidate, review)
    failures += ['contract397:' + k for k in typed_fail]
    missing += ['contract397:' + k for k in typed_missing]
    return {'failures': sorted(set(failures)), 'missing_evidence': sorted(set(missing)), 'pending_director_av': pending,
            'planning_gaps': gaps,
            'production_approved': False, 'director_approved': False}


class Controller:
    """Single SQLite transaction per transition; append-only event snapshots."""

    def __init__(self, root, database):
        self.root = Path(root).resolve()
        self.database = rc.path(self.root, str(database))
        self.database.parent.mkdir(parents=True, exist_ok=True)
        with closing(self.connect()) as con:
            con.executescript('''
                CREATE TABLE IF NOT EXISTS events (
                    seq INTEGER PRIMARY KEY, task TEXT NOT NULL, event_id TEXT UNIQUE NOT NULL,
                    request_hash TEXT NOT NULL, utc TEXT NOT NULL, action TEXT NOT NULL,
                    state TEXT NOT NULL, state_hash TEXT NOT NULL);
                CREATE TRIGGER IF NOT EXISTS events_no_update BEFORE UPDATE ON events
                    BEGIN SELECT RAISE(ABORT, 'immutable event'); END;
                CREATE TRIGGER IF NOT EXISTS events_no_delete BEFORE DELETE ON events
                    BEGIN SELECT RAISE(ABORT, 'immutable event'); END;
                CREATE TABLE IF NOT EXISTS heavy_job (
                    slot INTEGER PRIMARY KEY CHECK(slot=1), task TEXT, job_id TEXT UNIQUE);
                CREATE TABLE IF NOT EXISTS jobs (
                    job_id TEXT PRIMARY KEY, task TEXT, status TEXT NOT NULL);
                CREATE TABLE IF NOT EXISTS deliverables (
                    deliverable_id TEXT PRIMARY KEY, task TEXT UNIQUE NOT NULL);
                CREATE TABLE IF NOT EXISTS routing (
                    id TEXT PRIMARY KEY, utc TEXT NOT NULL, decision TEXT NOT NULL);
                CREATE TRIGGER IF NOT EXISTS routing_no_update BEFORE UPDATE ON routing
                    BEGIN SELECT RAISE(ABORT, 'immutable routing'); END;
                CREATE TRIGGER IF NOT EXISTS routing_no_delete BEFORE DELETE ON routing
                    BEGIN SELECT RAISE(ABORT, 'immutable routing'); END;
            ''')
            retro.install(con)
            from . import production_governance as gov
            gov.install(con)
            from . import output_review485
            output_review485.install(con)

    def route_request(self, request_id, request, continuation=None):
        from . import task_router as tr
        require(nonempty(request_id), 'REQUEST_ID_REQUIRED')
        rc.binding(self.root, request['authority'])
        with self.transaction() as con:
            parent = None
            if continuation:
                state = self._state(con, continuation)
                require(state.get('routing'), 'LEGACY_ROUTE_REQUIRES_MIGRATION')
                self._fresh(state)
                parent = state['routing']
                require(request.get('continuation') is True, 'CONTINUATION_DECLARATION_REQUIRED')
            decision = tr.decide(request, parent)
            decision.update(id=request_id, continuation_task=continuation)
            old = con.execute('SELECT decision FROM routing WHERE id=?', (request_id,)).fetchone()
            if old:
                require(json.loads(old[0]) == decision, 'REQUEST_ID_CONFLICT')
            else:
                con.execute('INSERT INTO routing VALUES(?,?,?)',
                            (request_id, datetime.now(timezone.utc).isoformat(), json.dumps(decision, sort_keys=True)))
        return decision

    def routing(self, request_id):
        from . import task_router as tr
        with closing(self.connect()) as con:
            row = con.execute('SELECT decision FROM routing WHERE id=?', (request_id,)).fetchone()
        require(row is not None, 'ROUTE_FIRST_REQUIRED')
        value = json.loads(row[0])
        tr.validate(self.root, value)
        return value

    def connect(self):
        con = sqlite3.connect(self.database, timeout=10)
        con.row_factory = sqlite3.Row
        return con

    @contextmanager
    def transaction(self):
        con = self.connect()
        try:
            con.execute('BEGIN IMMEDIATE')
            yield con
            con.commit()
        except BaseException:
            con.rollback()
            raise
        finally:
            con.close()

    def _state(self, con, task):
        row = con.execute('SELECT * FROM events WHERE task=? ORDER BY seq DESC LIMIT 1', (task,)).fetchone()
        require(row is not None, 'UNKNOWN_TASK')
        state = json.loads(row['state'])
        require(pk.digest(state) == row['state_hash'], 'CORRUPT_STATE')
        return state

    def state(self, task):
        with closing(self.connect()) as con:
            state = self._state(con, task)
        return {k: v for k, v in state.items() if k != 'ticket'}

    def events(self, task):
        with closing(self.connect()) as con:
            return [{'seq': r['seq'], 'utc': r['utc'], 'action': r['action'],
                     'stage': json.loads(r['state'])['stage'],
                     'planning_step': json.loads(r['state']).get('planning_step'),
                     'cycle': json.loads(r['state'])['cycle'],
                     'findings': json.loads(r['state']).get('findings', {})}
                    for r in con.execute('SELECT * FROM events WHERE task=? ORDER BY seq', (task,))]

    @pk.hash_checked
    def _change(self, task, event_id, action, payload, fn):
        require(nonempty(task) and nonempty(event_id), 'IDENTITY_REQUIRED')
        digest = pk.digest({'task': task, 'action': action, 'payload': payload})
        with self.transaction() as con:
            prior = con.execute('SELECT * FROM events WHERE event_id=?', (event_id,)).fetchone()
            if prior:
                require(prior['request_hash'] == digest, 'EVENT_ID_CONFLICT')
                old = json.loads(prior['state'])
                if action == 'deliver':
                    current = self._state(con, task)
                    require(current['stage'] in READY and current.get('fingerprint') == old.get('fingerprint')
                            and current.get('candidate') == old.get('candidate')
                            and current.get('result') == old.get('result'), 'STALE_RECEIPT')
                    self._fresh(current)
                    retro.guard(con, current, delivery=True)
                    retro.check_proofs(self.root, con, current)
                    if current['stage'] == 'COMPLETE':
                        bindings(self.root, current['result']['artifacts'])
                    else:
                        findings = review_result(self.root, current['brief'], current['candidate'], current['review'], current['fingerprint'])
                        require(not findings['failures'] and not findings['missing_evidence'], 'REVIEW_FAILED')
                return self._public(old)
            previous = con.execute('SELECT state FROM events WHERE task=? ORDER BY seq DESC LIMIT 1', (task,)).fetchone()
            previous = json.loads(previous[0]) if previous else None
            state = fn(con)
            if previous and previous['cycle'] != state['cycle']:
                from . import production_governance as gov
                gov.finish_cycle(con, previous, 'FAIL', 'cycle-result:' + event_id)
            if (state['route']=='production' and state['stage']=='REPLAN_REQUIRED'
                    and (not previous or previous['stage']!='REPLAN_REQUIRED')):
                retro.auto_outcome(con,state,'exhaustion:'+event_id,
                    [dict(requirement='__allowance__',status='NOT_TESTED',observation='Correction allowance exhausted; synthesis required before continuation.')],
                    origin='exhaustion',evidence={'authority':state['authority']})
            con.execute('INSERT INTO events(task,event_id,request_hash,utc,action,state,state_hash) VALUES(?,?,?,?,?,?,?)',
                        (task, event_id, digest, datetime.now(timezone.utc).isoformat(), action,
                         json.dumps(state, sort_keys=True), pk.digest(state)))
            return self._public(state)

    @staticmethod
    def _public(state):
        return {k: v for k, v in state.items() if k != 'ticket'}

    @staticmethod
    def _stage(state, stage):
        state['stage'] = stage
        state['ticket'] = secrets.token_hex(24) if stage in STAGES else None
        return state

    def create(self, task, route, authority, event_id, max_corrections=2, direction=None, mode='offline', admission=None):
        from . import task_router as tr
        require(route in ROUTES and type(max_corrections) is int and 0 <= max_corrections <= 20,
                'INVALID_ROUTE_OR_LIMIT')
        require(mode in {'offline', 'frozen_evidence', 'local_native'} and (mode == 'offline' or route == 'production'),
                'LIVE_DRIVER_NOT_QUALIFIED')
        rc.binding(self.root, authority)
        if admission is None:
            require(mode != 'local_native', 'ROUTE_FIRST_REQUIRED')
            # Historical offline fixtures remain reproducible, but now enter
            # routing first. This is not a prospectively classified live request.
            op = {'production': 'render', 'show': 'display', 'research': 'research',
                  'plan': 'plan', 'operations': 'backup', 'engineering': 'code'}[route]
            admission = 'legacy-simulation:' + event_id
            self.route_request(admission, {'text': (direction or {}).get('intent', 'Legacy ' + route),
                'operations': [op], 'authority': authority,
                'rationale': 'Offline/frozen compatibility record; not native authorization.'})
        routed = self.routing(admission)
        require(routed['route'] == route, 'REQUEST_ROUTE_MISMATCH')
        require(routed['request']['authority'] == authority, 'REQUEST_AUTHORITY_MISMATCH')
        require(routed.get('continuation_task') is None, 'CONTINUE_EXISTING_TASK_NO_NEW_LIMIT')
        if mode == 'local_native':
            require(self.database == self.root / tr.DATABASE, 'NATIVE_CANONICAL_CONTROLLER_REQUIRED')
        if route == 'production':
            from . import planning_pipeline as pp
            require(isinstance(direction, dict) and nonempty(direction.get('intent'))
                    and nonempty(direction.get('deliverable_id'))
                    and direction.get('references') and direction.get('protected'), 'DIRECTOR_CONTEXT_REQUIRED')
            require(isinstance(direction.get('beat_intents'), dict) and direction['beat_intents']
                    and all(nonempty(k) and nonempty(v) for k, v in direction['beat_intents'].items()),
                    'DIRECTOR_BEAT_SCOPE_REQUIRED')
            rows(direction['references'])
            for ref in direction['references']:
                rc.binding(self.root, ref['binding'])
            pp.sources(self.root, direction)
            pp.source_context(self.root, direction)
        def apply(con):
            require(not con.execute('SELECT 1 FROM events WHERE task=?', (task,)).fetchone(), 'TASK_EXISTS')
            if route == 'production':
                require(not con.execute('SELECT 1 FROM deliverables WHERE deliverable_id=?',
                                        (direction['deliverable_id'],)).fetchone(), 'DELIVERABLE_ALREADY_TRACKED')
                con.execute('INSERT INTO deliverables VALUES(?,?)', (direction['deliverable_id'], task))
                retro.append(con,task,'initialize','initialize',dict(version=retro.VERSION,engine=retro.engine()))
            return self._stage({'task': task, 'route': route, 'cycle': 0,
                                'max_corrections': max_corrections, 'authority': authority,
                                'direction': direction,
                                'routing': routed,
                                'planning_step': 'GROUNDING' if route == 'production' else None,
                                'planning_artifacts': {}, 'planning_version': 1,
                                'planning_engine': pp.engine_digest() if route == 'production' else None,
                                'mode': mode, 'offline_only': mode == 'offline',
                                'frozen_evidence_only': mode == 'frozen_evidence', 'production_approved': False},
                               'BRIEFING' if route == 'production' else 'LIGHTWEIGHT')
        result = self._change(task, event_id, 'create', [route, authority, max_corrections, direction, mode, admission], apply)
        from . import standing_authority528 as standing
        if route == 'production' and mode == 'local_native' and standing.policy(self.root):
            standing.grant(self, task, event_id + ':standing528')
        return result

    @pk.hash_checked
    def _fresh(self, state):
        with closing(self.connect()) as con:
            retro.fresh(con,state)
            retro.validate_evidence(self.root,con,state)
        if state.get('routing'):
            require(self.routing(state['routing']['id']) == state['routing'], 'ROUTE_CHANGED')
        rc.binding(self.root, state['authority'])
        if state.get('revision_authority'):
            rc.binding(self.root, state['revision_authority'])
        if state.get('direction'):
            from . import planning_pipeline as pp
            require(state.get('planning_version') == 1, 'LEGACY_PLANNING_REQUIRES_MIGRATION')
            require(state.get('planning_engine') == pp.engine_digest(), 'PLANNING_ENGINE_CHANGED_REVIEWED_MIGRATION_REQUIRED')
            pp.sources(self.root, state['direction'])
            for ref in state['direction']['references']:
                rc.binding(self.root, ref['binding'])
        if 'brief' in state:
            require(validate_brief(self.root, state['brief'], state['route'], state.get('mode', 'offline')) == state['fingerprint'],
                    'STALE_BRIEF')
        if state.get('candidate'):
            bindings(self.root, state['candidate']['artifacts'])

    @pk.hash_checked
    def packet(self, task):
        """Trusted adapter only: stage-scoped ticket, not included in progress log."""
        from . import expert_planning as ep
        with closing(self.connect()) as con:
            state = self._state(con, task)
        self._fresh(state)
        from . import production_governance as gov
        with self.transaction() as con:
            if state['stage'] in {'BRIEFING', 'EXECUTING'}:
                gov.reserve(con, state,self.root)
        with closing(self.connect()) as con:
            if state['stage']=='EXECUTING':
                retro.guard(con,state)
                retro.check_proofs(self.root,con,state)
            retrospective = retro.packet(con,state)
        require(state['stage'] in STAGES, 'NO_STAGE_DISPATCH')
        packet = {'task': task, 'stage': state['stage'], 'actor': stage_actor(state),
                  'ticket': state['ticket'], 'cycle': state['cycle'],
                  'max_corrections': state['max_corrections'], 'offline_only': state['offline_only'],
                  'frozen_evidence_only': state.get('frozen_evidence_only', False),
                  'direction': state['direction'], 'authority': state['authority']}
        packet['retrospective'] = retrospective
        from . import reference_readiness as rr
        packet['reference_contract'] = rr.contract()
        from . import qualification517
        scoped_brief=state.get('brief') or state.get('planning_artifacts',{}).get('STRATEGIZING',{}).get('brief',{})
        transfer=scoped_brief.get('learning_transfer517')
        selected=sorted({i for d in transfer['derivations'] for i in d['principles']}) if transfer else None
        learning = qualification517.context(self.root, selected)
        if learning:
            packet['transfer_instruction517'] = ('Apply or exclude these source-bound causal principles to this actual task. '
                'Derive mechanism-specific observable criteria, references and coupled regions; do not copy old poses. '
                'Covered native briefs require learning_transfer517, while semantic quality still needs an actual challenge.')
        from . import planning_pipeline as pp
        if state.get('direction'):
            packet['source_context'] = pp.source_context(self.root, state['direction'])
            _, fresh = pp.sources(self.root, state['direction'])
            packet['grounding_knowledge'] = {'packet_digest': fresh['packet_digest'],
                                            'obligations': fresh['obligations']}
        if learning:
            packet.setdefault('source_context',{})['causal_learning517'] = learning
        if state.get('revision_authority'):
            packet['direction_revision'] = {'reason': state['revision_reason'],
                'source_context': pp.source_context(self.root, {'context_sources': [
                    {'id': 'revision', 'binding': state['revision_authority'],
                     **({'lines': state['revision_authority']['lines']} if 'lines' in state['revision_authority'] else {})}]})}
        if state['stage'] == 'BRIEFING':
            packet.update(pp.packet(state))
            packet['expert_instruction'] = pp.GOALS[state['planning_step']]
            packet['expert_contract'] = ep.contract()
            return self._compact_packet397(state, packet)
        if 'brief' in state:
            packet.update(brief=state['brief'], fingerprint=state['fingerprint'])
        if packet['actor'] == 'planner':
            packet['expert_instruction'] = ep.PLANNER_INSTRUCTION
            packet['expert_contract'] = ep.contract()
        elif packet['actor'] == 'reviewer':
            packet['expert_instruction'] = ep.REVIEWER_INSTRUCTION
        if STAGES.get(state['stage']) == 'reviewer':
            packet['candidate'] = state['candidate']
            # Builder's narrative/application claims are deliberately not supplied.
        elif state.get('findings'):
            packet['feedback'] = state['findings']
        return self._compact_packet397(state, packet)

    def _compact_packet397(self, state, packet):
        from . import production_governance as gov, production_contracts as pc
        with closing(self.connect()) as con:
            s = gov.snapshot(con)
        if state['task'] not in s['tasks']: return packet
        summary = gov.task_progress(s, state['task'])
        return pc.compact_packet(packet, summary,
            maximum=s['tasks'][state['task']]['profile']['context_bytes'],
            source_transport402=state.get('predispatch_transport_repairs')==1)

    def submit(self, task, actor, ticket, result, event_id):
        def apply(con):
            state = self._state(con, task)
            require(stage_actor(state) == actor and state['ticket'] == ticket,
                    'WRONG_STAGE_OR_TICKET')
            require(not con.execute('SELECT 1 FROM heavy_job WHERE task=?', (task,)).fetchone(), 'JOB_STILL_ACTIVE')
            self._fresh(state)
            from . import production_governance as gov
            if state['stage'] in {'BRIEFING', 'EXECUTING'}:
                gov.reserve(con, state,self.root)
            else:
                gov.guard(con, state, operation='review', allow_existing=True,root=self.root)
            if state['stage'] == 'BRIEFING':
                return self._planning_submit(state, result, con, event_id)
            if actor == 'builder':
                retro.guard(con,state)
                retro.check_proofs(self.root,con,state)
                from . import expert_planning as ep
                ep.validate_execution(state['brief'], result)
                require(result['fingerprint'] == state['fingerprint'], 'BUILDER_STALE_BRIEF')
                references = rows(state['brief']['references'])
                uses = result['reference_uses']
                require(set(uses) == set(references), 'EXECUTION_REFERENCE_COVERAGE')
                for rid, ref in references.items():
                    require(uses[rid].get('reference_digest') == pk.digest(ref) and
                            nonempty(uses[rid].get('application')), 'EXECUTION_REFERENCE_ROLE_LOST')
                candidate = result['candidate']
                require(nonempty(candidate.get('version')), 'CANDIDATE_VERSION')
                bindings(self.root, candidate['artifacts'])
                if state.get('mode') == 'local_native':
                    from .native_admission import validate_candidate
                    validate_candidate(self, state, result)
                state['candidate'] = candidate
                state['builder_record'] = result
                state['evidence_cycles'] = 0
                return self._stage(state, 'REVIEWING')
            findings = review_result(self.root, state['brief'], state['candidate'], result, state['fingerprint'])
            if not findings['failures'] and not findings['missing_evidence'] and state['brief'].get('production_contract397'):
                from . import output_review485
                visual = {c['id'] for c in state['brief']['production_contract397']['criteria']
                          if c['kind'] == 'judgment' and not c['human_av']}
                if visual:
                    output_review485.validate_promotion(self.root, con, state, state['candidate'], result, visual)
            state['review'] = result
            state['findings'] = findings
            gov.finish_cycle(con, state, 'FAIL' if findings['failures'] else
                             ('UNKNOWN' if findings['missing_evidence'] else 'PASS'), 'cycle-result:' + event_id)
            if not findings['failures'] and not findings['missing_evidence'] and state['brief'].get('production_contract397'):
                from . import production_contracts as pc
                _, _, features = pc.review(self.root, state['brief'], state['candidate'], result)
                for feature in features:
                    gov.record_proof(self.root, con, state, 'qualified:' + event_id + ':' + feature,
                        dict(id=event_id + ':' + feature, task=task, cycle=state['cycle'], feature=feature,
                             validated_contract=pk.digest(state['brief']['production_contract397']),
                             conditions={'scope': state['brief']['scope'], 'candidate': pk.digest(state['candidate']),
                                         'candidate_digest485': pk.digest(state['candidate']),
                                         'criteria485': [c['id'] for c in state['brief']['production_contract397']['criteria']
                                                         if c['kind']=='judgment' and not c['human_av']],
                                         'output_review485': result.get('output_review485')},
                             evidence={**state['candidate']['artifacts'],
                                       **{k:v['binding'] for k,v in result['evidence'].items()}}))
            observations = [dict(requirement=r['id'],status=('NOT_TESTED' if r['status']=='NOT_RUN' else r['status']),
                                 observation=r['observation']) for r in result['checks']]
            # A general visible/reference/intent veto cannot be hidden by PASS
            # rows. Preserve an aggregate issue in addition to specific checks.
            if findings['failures']:
                observations.append(dict(requirement='__whole_result__',status='FAIL',observation='; '.join(findings['failures'])))
            def capture():
                retro.auto_outcome(con,state,'review:'+event_id,observations,origin='final_review',
                                   evidence={k:v['binding'] for k,v in result['evidence'].items()},extra=result.get('retrospective_observations'))
                gov.capture_outcomes(con,state,observations,'feature-result:'+event_id)
            if findings['planning_gaps']:
                capture()
                return self._planning_repair(state, 'DERIVING', findings['planning_gaps'])
            if findings['failures']:
                if state['cycle'] >= state['max_corrections']:
                    self._stage(state, 'REPLAN_REQUIRED'); capture(); return state
                capture()
                state['cycle'] += 1
                return self._stage(state, 'EXECUTING')
            if findings['missing_evidence']:
                capture()
                state['evidence_cycles'] = state.get('evidence_cycles', 0) + 1
                return self._stage(state, 'EVIDENCE_NEEDED' if state['evidence_cycles'] <= 2 else 'BLOCKED')
            capture()
            retro.append(con,task,'closure:'+event_id,'closure',dict(
                result='AWAITING_DIRECTOR_AV' if findings['pending_director_av'] else 'AWAITING_DIRECTOR',
                candidate=state['candidate'],scope=state['brief']['scope'],
                pending=findings['pending_director_av'],production_approved=False))
            return self._stage(state, 'READY_FOR_DIRECTOR_AV' if findings['pending_director_av'] else 'READY_FOR_DIRECTOR')
        return self._change(task, event_id, 'submit:' + actor, [ticket, result], apply)

    def _planning_repair(self, state, target, feedback):
        from . import planning_pipeline as pp
        state['planning_feedback'] = feedback
        if state['cycle'] >= state['max_corrections']:
            return self._stage(state, 'REPLAN_REQUIRED')
        state['cycle'] += 1
        pp.invalidate(state, target)
        return self._stage(state, 'BRIEFING')

    def _planning_submit(self, state, result, con, event_id):
        from . import planning_pipeline as pp
        require(result.get('input_digest') == pp.input_digest(state), 'STALE_PLANNING_INPUT')
        step, direction = state['planning_step'], state['direction']
        if result.get('outcome') == 'needs_director':
            pp.director_decision(result)
            state['decision'] = result['decision']
            return self._stage(state, 'DIRECTOR_DECISION')
        artifacts = state['planning_artifacts']
        if step == 'CHALLENGING':
            target = pp.challenge(direction, result, root=self.root,
                                  readiness=artifacts.get('GROUNDING', {}).get('reference_readiness'),
                                  work_unit=artifacts['STRATEGIZING']['brief'].get('work_unit'))
            if target:
                retro.auto_outcome(con,state,'challenge:'+event_id,
                    [dict(requirement='__planning__',status='FAIL',observation=str(result['issues']))],origin='planning_challenge',
                    extra=result.get('retrospective_observations'))
                return self._planning_repair(state, target, result['issues'])
            brief = artifacts['STRATEGIZING']['brief']
            state['fingerprint'] = validate_brief(self.root, brief, state['route'], state.get('mode', 'offline'))
            from . import production_governance as gov
            gov.validate_plan(con,state,brief,self.root)
            state['brief'] = brief
            state['planning_admission'] = result
            retro.plan(con,state,'plan:'+event_id,brief,self.root)
            return self._stage(state, 'EXECUTING')
        require(result.get('outcome') == 'complete' and isinstance(result.get('artifact'), dict), 'PLANNING_ARTIFACT_REQUIRED')
        data = result['artifact']
        if step == 'GROUNDING': pp.grounding(self.root, direction, data,
                                            reference_required=state.get('mode') == 'local_native')
        elif step == 'DERIVING': pp.derivation(self.root, direction, artifacts['GROUNDING'], data)
        elif step == 'STRATEGIZING':
            if data.get('brief', {}).get('expert_plan', {}).get('challenge', {}).get('plan_digest') == '__PARENT_COMPUTES__':
                from . import expert_planning as ep
                data = json.loads(json.dumps(data))
                data['brief'] = ep.seal_planner_response(data['brief'])
            pp.strategy(direction, artifacts['DERIVING'], data, root=self.root)
            validate_brief(self.root, data['brief'], state['route'], state.get('mode', 'offline'))
        else: require(False, 'UNKNOWN_PLANNING_STEP')
        artifacts[step] = data
        state['planning_step'] = pp.STEPS[pp.STEPS.index(step) + 1]
        return self._stage(state, 'BRIEFING')

    def replan(self, task, target, reason, event_id):
        """Agent-owned in-scope method correction; no new authority or counter reset."""
        from . import planning_pipeline as pp
        require(target in pp.STEPS[:3] and nonempty(reason), 'REPLAN_TARGET_REASON')
        def apply(con):
            state = self._state(con, task)
            require(state['route'] == 'production' and state['stage'] not in {'DIRECTOR_DECISION', 'REPLAN_REQUIRED'}, 'REPLAN_NOT_AVAILABLE')
            require(not con.execute('SELECT 1 FROM heavy_job WHERE task=?', (task,)).fetchone(), 'JOB_STILL_ACTIVE')
            self._fresh(state)
            require(all(s in state['planning_artifacts'] for s in pp.STEPS[:pp.STEPS.index(target)]), 'MISSING_UPSTREAM_PLAN')
            return self._planning_repair(state, target, [reason])
        return self._change(task, event_id, 'replan', [target, reason], apply)

    def recover_native_control(self, task, admission, direction, reason, event_id, *, registration_evidence=None, startup_allowance=None, recovery528=None):
        """Bounded technical recovery, never an artistic review/correction reset.

        Only failed source-preserving controls qualify. A fresh continuation
        authority is required and all planning stages are invalidated. Three
        recoveries total per task, independent of event/admission/plan names.
        Closed runs and original authority remain in the append-only history.
        """
        from . import planning_pipeline as pp
        require(nonempty(reason), 'RECOVERY_REASON')
        routed = self.routing(admission)
        require(routed.get('continuation_task') == task, 'RECOVERY_CONTINUATION_REQUIRED')
        rc.binding(self.root, routed['request']['authority'])
        pp.sources(self.root, direction)
        pp.source_context(self.root, direction)
        def apply(con):
            state = self._state(con, task)
            retro.fresh(con,state)
            require(state['mode'] == 'local_native' and state['stage'] in {'EXECUTING', 'REPLAN_REQUIRED'},
                    'RECOVERY_NATIVE_STATE')
            require(not con.execute('SELECT 1 FROM heavy_job').fetchone(), 'JOB_STILL_ACTIVE')
            require(not state.get('candidate') and not state.get('review'), 'RECOVERY_NOT_ARTISTIC_RETRY')
            recovery_limit = 3
            if startup_allowance is not None:
                from .native_startup_recovery import allowance_limit
                recovery_limit = allowance_limit(self.root, state, startup_allowance, retry=True)
            require(recovery528 is not None or state.get('technical_recoveries', 0) < recovery_limit, 'TECHNICAL_RECOVERY_LIMIT')
            for key in ('intent', 'deliverable_id', 'references', 'protected', 'beat_intents'):
                require(direction[key] == state['direction'][key], 'RECOVERY_SCOPE_CHANGED:' + key)
            runs = [json.loads(r[0]) for r in con.execute(
                'SELECT record FROM native_runs WHERE task=? AND cycle=? AND fingerprint=?',
                (task, state['cycle'], state.get('fingerprint')))]
            registration=False
            planned=state['planning_artifacts']['STRATEGIZING']['steps']
            if registration_evidence:
                # One of the existing three technical recoveries may repair a
                # reviewed diagnostic registration rejected before any worker.
                # This is not an artistic retry or a generic custom-code route.
                bindings(self.root,registration_evidence)
                cycle_runs=[json.loads(row[0]) for row in con.execute('SELECT record FROM native_runs WHERE task=? AND cycle=?',(task,state['cycle']))]
                if cycle_runs:
                    # Exact409 owner-preflight rejection, before apply's mutation
                    # loop or the diagnostic handler. This is not arbitrary worker
                    # recovery; preserve the failed run and existing recovery cap.
                    require(len(cycle_runs)==1 and len(runs)==1 and runs[0]['status']=='FAILED','RECOVERY_REGISTRATION_NATIVE_EXISTS')
                    guard=registration_evidence.get('worker_guard')
                    require(guard is not None,'RECOVERY_GUARD_EVIDENCE')
                    status=pk.read_json(self.root,guard['path'])
                    require(guard['path']=='.runtime/factory-native/'+runs[0]['id']+'/worker-status.json' and status.get('error')=='ValueError: PATCH_EXISTING_MESH' and status.get('artifacts')==[] and status.get('ok') is False,'RECOVERY_NOT_OWNER_PREFLIGHT')
                recipes=[pk.read_json(self.root,x['native_recipe']['path']) for x in planned]
                require(len(recipes)==2 and all(q.get('operation')=='nihang_patch' and len(q.get('edits',[]))==1 and q['edits'][0].get('kind')=='mounted_causal409_export' for q in recipes),'RECOVERY_ONLY_CAUSAL_EXPORT')
                require({q['edits'][0].get('source') for q in recipes}=={'old42','new80'},'RECOVERY_CAUSAL_PAIR')
                ops=state['brief']['production_contract397']['operations']
                require(all(q['class']=='control' and not q['requires'] and q['produces']==['transport'] for q in ops),'RECOVERY_TRANSPORT_ONLY')
                registration=True
            require(registration or (runs and any(r['status'] == 'FAILED' for r in runs)
                    and all(r['status'] in {'FAILED', 'RETURNED'} for r in runs)), 'RECOVERY_NO_CLOSED_FAILURE')
            for run in runs:
                verdict = con.execute('SELECT record FROM native_reviews WHERE run=?', (run['id'],)).fetchone()
                require(not verdict or json.loads(verdict[0])['verdict'] == 'PASS', 'RECOVERY_NOT_ARTISTIC_RETRY')
            startup_evidence={}
            # Authoring can be retried only when the exact unchanged handler
            # demonstrably never reached Python. Retain the failed charged cycle.
            fixed=all(x.get('native_recipe') and pk.read_json(self.root,x['native_recipe']['path'])['operation'] in {'nihang_save','nihang_render'} for x in planned)
            if (not fixed or recovery528 is not None) and not registration:
                from .native_startup_recovery import verify
                from .native_admission import engine_digest
                require(len(runs)==1 and runs[0]['status']=='FAILED','RECOVERY_ONLY_UNSTARTED_JOB')
                step=next(x for x in planned if x['id']==runs[0]['step'])
                startup_evidence=verify(self.root,runs[0],step,engine_digest())
            require(startup_allowance is None or bool(startup_evidence), 'ALLOWANCE_ONLY_VERIFIED_STARTUP')
            if recovery528 is not None:
                require(bool(startup_evidence), 'STANDING528_ONLY_VERIFIED_STARTUP')
                recovery_record = pk.read_json(self.root, recovery528['path'])
                require(recovery_record.get('failed_run') == runs[0]['id']
                        and recovery_record.get('startup_evidence') == startup_evidence,
                        'STANDING528_EXACT_STARTUP_FAILURE')
                from .standing_authority528 import consume
                consume(self.root, con, state, 'startup', recovery528, event_id + ':reserve528')
            for step in planned:
                recipe=step.get('native_recipe');require(recipe is not None,'RECOVERY_ONLY_FIXED_CONTROLS');rc.binding(self.root,recipe)
            old_sources = {s['id']: s for s in state['direction']['context_sources']}
            new_sources = {s['id']: s for s in direction['context_sources']}
            require(set(old_sources) <= set(new_sources), 'RECOVERY_SOURCE_OMISSION')
            for sid, source in old_sources.items():
                require(source['status'] == new_sources[sid]['status']
                        and source['required'] == new_sources[sid]['required'], 'RECOVERY_SOURCE_AUTHORITY_CHANGED')
            state['technical_recoveries'] = state.get('technical_recoveries', 0) + 1
            state.setdefault('recovery_history', []).append({'admission': admission, 'reason': reason,
                'failed_runs': [r['id'] for r in runs if r['status'] == 'FAILED'],
                'prior_fingerprint': state.get('fingerprint'), 'prior_engine': state['planning_engine'],
                'verified_startup_failure':bool(startup_evidence),'startup_evidence':startup_evidence,
                'registration_recovery':registration,'registration_evidence':registration_evidence if registration else None,
                'cycle':state['cycle'],'recipes':[x['native_recipe'] for x in planned],
                **({'startup_allowance':startup_allowance} if startup_allowance is not None else {}),
                **({'recovery528':recovery528} if recovery528 is not None else {})})
            state['revision_authority'] = routed['request']['authority']
            state['revision_reason'] = reason
            state['direction'] = direction
            state['planning_engine'] = pp.engine_digest()
            pp.invalidate(state, 'GROUNDING')
            return self._stage(state, 'BRIEFING')
        payload=[admission,direction,reason]+([registration_evidence] if registration_evidence is not None else [])
        if startup_allowance is not None: payload.append(startup_allowance)
        if recovery528 is not None: payload.append(recovery528)
        return self._change(task, event_id, 'recover_native_control', payload, apply)

    def reconcile_recovery_planner(self, task, admission, reason, event_id, *, direction=None):
        """Repair planner implementation before any recovered plan/worker exists."""
        from . import planning_pipeline as pp
        routed = self.routing(admission)
        rc.binding(self.root, routed['request']['authority'])
        require(nonempty(reason), 'RECOVERY_REASON')
        def apply(con):
            state = self._state(con, task)
            retro.fresh(con,state)
            require(state['stage'] == 'BRIEFING' and state['planning_step'] == 'GROUNDING'
                    and not state['planning_artifacts'] and state.get('recovery_history'), 'RECOVERY_PLAN_ALREADY_STARTED')
            require(state['recovery_history'][-1]['admission'] == admission
                    and routed.get('continuation_task') == task, 'RECOVERY_CONTINUATION_REQUIRED')
            require(not con.execute('SELECT 1 FROM heavy_job').fetchone(), 'JOB_STILL_ACTIVE')
            if direction is not None:
                for key in ('intent','deliverable_id','references','protected','beat_intents'):
                    require(direction[key]==state['direction'][key],'RECOVERY_SCOPE_CHANGED:'+key)
                before={x['id']:x for x in state['direction']['context_sources']}
                after={x['id']:x for x in direction['context_sources']}
                require(set(before)<=set(after),'RECOVERY_SOURCE_OMISSION')
                for sid,source in before.items():
                    require(all(source[k]==after[sid][k] for k in ('category','status','required','statement','scope')),'RECOVERY_SOURCE_AUTHORITY_CHANGED')
                pp.sources(self.root,direction);pp.source_context(self.root,direction)
                state['direction']=direction
            state['revision_reason'] = reason
            state['planning_engine'] = pp.engine_digest()
            return self._stage(state, 'BRIEFING')
        return self._change(task, event_id, 'reconcile_recovery_planner', [admission, reason]+([direction] if direction is not None else []), apply)

    def revise(self, task, brief, decision, reason, event_id, *, grounding=None):
        """Controller-owned Director direction update. Never resets the retry cap."""
        rc.binding(self.root, decision)
        require(nonempty(reason), 'REVISION_REASON')
        def apply(con):
            state = self._state(con, task)
            retro.fresh(con,state)
            require(state['route'] == 'production', 'WRONG_ROUTE')
            require(not con.execute('SELECT 1 FROM heavy_job WHERE task=?', (task,)).fetchone(), 'JOB_STILL_ACTIVE')
            from . import outcome_review463 as outcome
            outcome.reconcile(self.root, state.get('brief', {}), brief, decision)
            validate_brief(self.root, brief, state['route'], state.get('mode', 'offline'))
            # Direction and its reviewed knowledge packet may change together.
            # Serial reground+revise used two correction slots and could not
            # bind a new knowledge-task path during revision. Keep this atomic,
            # preserving every required source role/status and prior history.
            if grounding is not None:
                require(nonempty(grounding.get('reason')) and grounding.get('evidence'), 'REVISION_GROUNDING_RECORD')
                for item in grounding['evidence'].values(): rc.binding(self.root,item)
                updated=rows(grounding['context_sources'])
                for old in state['direction']['context_sources']:
                    require(not old['required'] or old['id'] in updated, 'REQUIRED_SOURCE_DROPPED')
                    if old['id'] in updated:
                        require(all(updated[old['id']].get(k)==old[k] for k in
                            ('category','status','required','statement','scope')), 'REGROUND_AUTHORITY_CHANGED')
                state['direction']['context_sources']=grounding['context_sources']
            state.update(revision_reason=reason, revision_authority=decision)
            state['direction'].update(intent=brief['intent'], references=brief['references'], protected=brief['protected'],
                                      beat_intents=brief['expert_plan']['beat_intents'],
                                      knowledge_task=brief['knowledge_task'], knowledge_digest=brief['knowledge_digest'])
            if grounding is not None and grounding.get('context_expansion528'):
                state['direction']['context_expansion528'] = grounding['context_expansion528']
            if brief.get('reference_readiness') is not None:
                state['direction']['reference_scope'] = brief['reference_readiness']['scope']
            # Explicit reviewed rebase only. Metadata/status cannot be silently
            # rewritten; source hashes must be bound in the revised brief.
            for source in state['direction']['context_sources']:
                matches = list({pk.digest(b): b for b in brief['source_bindings'].values()
                                if b['path'] == source['binding']['path']}.values())
                require(len(matches) == 1, 'REVISION_SOURCE_COVERAGE')
                source['binding'] = matches[0]
            from . import planning_pipeline as pp
            pp.sources(self.root, state['direction'])
            pp.source_context(self.root, state['direction'])
            state['planning_engine'] = pp.engine_digest()
            state.pop('decision', None)
            return self._planning_repair(state, 'GROUNDING', [reason])
        return self._change(task, event_id, 'revise', [brief, decision, reason, grounding], apply)

    def refresh_unstarted_bindings438(self, task, brief, context_sources, decision, evidence, event_id):
        """Repair a revision draft before its first planning reservation.

        No started attempt, artistic target or charged cycle can be replaced here.
        This is not native/startup recovery and never renews those old counters.
        """
        from . import production_governance as gov, planning_pipeline as pp
        rc.binding(self.root,decision);bindings(self.root,evidence)
        def target(b):
            unit=b.get('work_unit',{})
            return pk.digest(dict(intent=b['intent'],protected=b['protected'],references=b['references'],
                criteria=b.get('production_contract397',{}).get('criteria',b['requirements']),
                allowed=unit.get('allowed_domains'),frozen=unit.get('frozen_domains')))
        def apply(con):
            state=self._state(con,task)
            require(state['stage']=='BRIEFING' and state['planning_step']=='GROUNDING' and
                    not state['planning_artifacts'] and not state.get('candidate') and not state.get('review'),
                    'DRAFT438_ALREADY_STARTED')
            require(not con.execute('SELECT 1 FROM heavy_job').fetchone(),'JOB_STILL_ACTIVE')
            require(not con.execute('SELECT 1 FROM native_runs WHERE task=? AND cycle=?',
                                    (task,state['cycle'])).fetchone(),'DRAFT438_NATIVE_EXISTS')
            require(task+':'+str(state['cycle']) not in gov.snapshot(con)['cycles'],'DRAFT438_ALREADY_RESERVED')
            require(decision==state.get('revision_authority'),'DRAFT438_AUTHORITY_CHANGED')
            prior=con.execute("SELECT state FROM events WHERE task=? AND json_extract(state,'$.stage')='EXECUTING' ORDER BY seq DESC LIMIT 1",(task,)).fetchone()
            require(prior is not None and target(json.loads(prior[0])['brief'])==target(brief),'DRAFT438_TARGET_CHANGED')
            validate_brief(self.root,brief,state['route'],state.get('mode','offline'))
            updated=rows(context_sources)
            for old in state['direction']['context_sources']:
                require(old['id'] in updated and all(updated[old['id']].get(k)==old[k]
                    for k in ('category','status','required','statement','scope')),'DRAFT438_SOURCE_AUTHORITY_CHANGED')
            state['direction'].update(context_sources=context_sources,knowledge_task=brief['knowledge_task'],
                                      knowledge_digest=brief['knowledge_digest'])
            pp.sources(self.root,state['direction']);pp.source_context(self.root,state['direction'])
            state['planning_engine']=pp.engine_digest()
            state.setdefault('unstarted_binding_repairs438',[]).append(dict(cycle=state['cycle'],
                authority=decision,evidence=evidence,meaning='Unreserved draft only; no charged attempt/counter/refund.'))
            return state
        return self._change(task,event_id,'refresh_unstarted_bindings438',
                            [brief,context_sources,decision,evidence],apply)

    def repair_predispatch_transport(self, task, admission, evidence, reason, event_id):
        """One reviewed planner-transport repair before any native execution.

        Preserves current cycle, ceiling, failures and all authority/direction.
        Cannot repair an artistic rejection, re-run a worker, or renew allowance.
        """
        from . import planning_pipeline as pp
        routed=self.routing(admission)
        rc.binding(self.root,routed['request']['authority'])
        require(routed.get('continuation_task')==task,'PREDISPATCH_CONTINUATION_REQUIRED')
        bindings(self.root,evidence)
        require(nonempty(reason) and evidence,'PREDISPATCH_REVIEW_REQUIRED')
        def apply(con):
            state=self._state(con,task);retro.fresh(con,state)
            require(state['stage']=='BRIEFING' and state['cycle']<=state['max_corrections']
                    and not state.get('candidate') and not state.get('review'),'PREDISPATCH_ONLY')
            if evidence.get('standing528'):
                from .standing_authority528 import consume
                consume(self.root, con, state, 'admission', evidence['standing528'], event_id + ':reserve528')
            else:
                require(state.get('predispatch_transport_repairs',0)<1,'PREDISPATCH_REPAIR_EXHAUSTED')
            require(not con.execute('SELECT 1 FROM heavy_job').fetchone(),'JOB_STILL_ACTIVE')
            require(not con.execute('SELECT 1 FROM native_runs WHERE task=? AND cycle=?',(task,state['cycle'])).fetchone(),'PREDISPATCH_NATIVE_ALREADY_ATTEMPTED')
            require(routed['request']['authority']==(state.get('revision_authority') or state['authority']),'PREDISPATCH_AUTHORITY_CHANGED')
            pp.sources(self.root,state['direction']);pp.source_context(self.root,state['direction'])
            state['predispatch_transport_repairs']=1
            state.setdefault('predispatch_transport_history',[]).append(dict(reason=reason,evidence=evidence,
                prior_engine=state['planning_engine'],prior_planning_artifacts=state.get('planning_artifacts',{})))
            state['planning_engine']=pp.engine_digest();pp.invalidate(state,'GROUNDING')
            state['planning_feedback']=[reason]
            return self._stage(state,'BRIEFING')
        return self._change(task,event_id,'repair_predispatch_transport',[admission,evidence,reason],apply)

    def reconcile_predispatch_transport(self, task, evidence, reason, event_id, *, context_expansion528=None):
        """Finish the same bounded transport repair; never retries native art."""
        from . import planning_pipeline as pp
        bindings(self.root,evidence);require(nonempty(reason) and evidence,'PREDISPATCH_REVIEW_REQUIRED')
        def apply(con):
            state=self._state(con,task);retro.fresh(con,state)
            require(state.get('predispatch_transport_repairs')==1 and state['stage']=='BRIEFING'
                    and not state.get('candidate') and not state.get('review'),'PREDISPATCH_ONLY')
            if evidence.get('standing528'):
                from .standing_authority528 import consume
                consume(self.root, con, state, 'admission', evidence['standing528'], event_id + ':reserve528')
            else:
                require(state.get('predispatch_transport_reconciliations',0)<3,'PREDISPATCH_RECONCILIATION_EXHAUSTED')
            require(not con.execute('SELECT 1 FROM heavy_job').fetchone(),'JOB_STILL_ACTIVE')
            require(not con.execute('SELECT 1 FROM native_runs WHERE task=? AND cycle=?',(task,state['cycle'])).fetchone(),'PREDISPATCH_NATIVE_ALREADY_ATTEMPTED')
            if context_expansion528 is not None:
                require(evidence.get('standing528'), 'STANDING528_BOUND_ADMISSION_REPAIR')
                from .standing_authority528 import context_expansion
                context_expansion(self.root, context_expansion528, sources=state['direction']['context_sources'])
                state['direction']['context_expansion528'] = context_expansion528
            pp.sources(self.root,state['direction']);pp.source_context(self.root,state['direction'])
            state['predispatch_transport_reconciliations']=state.get('predispatch_transport_reconciliations',0)+1
            state['predispatch_transport_history'].append(dict(reason=reason,evidence=evidence,prior_engine=state['planning_engine'],prior_planning_artifacts=state.get('planning_artifacts',{})))
            state['planning_engine']=pp.engine_digest();pp.invalidate(state,'GROUNDING')
            state['planning_feedback']=[reason]
            return self._stage(state,'BRIEFING')
        return self._change(task,event_id,'reconcile_predispatch_transport',[evidence,reason,context_expansion528],apply)

    def reground(self, task, context_sources, knowledge_task, knowledge_digest, reason, event_id):
        """Trusted source reconciliation, not a model response or new creative authority.

        May add reviewed sources/rebase bytes; cannot drop required sources or
        promote their status. Original intent, reference roles and limits survive.
        """
        from . import planning_pipeline as pp
        require(nonempty(reason), 'REGROUND_REASON')
        def apply(con):
            state = self._state(con, task)
            retro.fresh(con,state)
            require(state['route'] == 'production' and state['stage'] not in {'DIRECTOR_DECISION', 'REPLAN_REQUIRED'}, 'REGROUND_NOT_AVAILABLE')
            require(not con.execute('SELECT 1 FROM heavy_job WHERE task=?', (task,)).fetchone(), 'JOB_STILL_ACTIVE')
            rc.binding(self.root, state['authority'])
            updated = rows(context_sources)
            for old in state['direction']['context_sources']:
                require(not old['required'] or old['id'] in updated, 'REQUIRED_SOURCE_DROPPED')
                if old['id'] in updated:
                    require(all(updated[old['id']].get(k) == old[k] for k in ('category', 'status', 'required', 'statement', 'scope')), 'REGROUND_AUTHORITY_CHANGED')
            state['direction'].update(context_sources=context_sources, knowledge_task=knowledge_task, knowledge_digest=knowledge_digest)
            pp.sources(self.root, state['direction']); pp.source_context(self.root, state['direction'])
            state['planning_engine'] = pp.engine_digest()
            return self._planning_repair(state, 'GROUNDING', [reason])
        return self._change(task, event_id, 'reground', [context_sources, knowledge_task, knowledge_digest, reason], apply)

    def complete_lightweight(self, task, result, event_id):
        def apply(con):
            state = self._state(con, task)
            require(state['stage'] == 'LIGHTWEIGHT', 'WRONG_ROUTE')
            self._fresh(state)
            require(result.get('offline_only') is True and nonempty(result.get('verification')),
                    'LIGHTWEIGHT_VERIFICATION')
            bindings(self.root, result['artifacts'])
            state['result'] = result
            return self._stage(state, 'COMPLETE')
        return self._change(task, event_id, 'complete_lightweight', result, apply)

    def deliver(self, task, event_id):
        def apply(con):
            state = self._state(con, task)
            require(state['stage'] in READY, 'NOT_READY')
            self._fresh(state)
            retro.guard(con,state,delivery=True)
            retro.check_proofs(self.root,con,state)
            if state['stage'] == 'COMPLETE':
                bindings(self.root, state['result']['artifacts'])
            else:
                findings = review_result(self.root, state['brief'], state['candidate'], state['review'], state['fingerprint'])
                require(not findings['failures'] and not findings['missing_evidence'], 'REVIEW_FAILED')
                from . import output_review485
                output_review485.validate_state_handoff(self.root, con, state)
            state['receipt'] = {'stage': state['stage'], 'offline_replay_only': state['offline_only'],
                                'frozen_evidence_only': state.get('frozen_evidence_only', False),
                                'production_approved': False, 'director_approved': False,
                                'artifacts': state.get('candidate', state.get('result'))['artifacts']}
            return state
        return self._change(task, event_id, 'deliver', {}, apply)

    def job(self, task, job_id, action, event_id):
        """Reservation only, no process launch. Crashed jobs require explicit release."""
        require(action in {'acquire', 'release'}, 'INVALID_JOB_ACTION')
        def apply(con):
            state = self._state(con, task)
            if action == 'acquire':
                self._fresh(state)
                from . import production_governance as gov
                gov.reserve(con, state,self.root)
                retro.guard(con,state)
                retro.check_proofs(self.root,con,state)
                require(state['stage'] == 'EXECUTING', 'JOB_OUTSIDE_EXECUTION')
                require(not con.execute('SELECT 1 FROM heavy_job').fetchone(), 'HEAVY_JOB_BUSY')
                require(not con.execute('SELECT 1 FROM jobs WHERE job_id=?', (job_id,)).fetchone(), 'DUPLICATE_JOB')
                con.execute('INSERT INTO jobs VALUES(?,?,?)', (job_id, task, 'ACTIVE'))
                con.execute('INSERT INTO heavy_job VALUES(1,?,?)', (task, job_id))
            else:
                require(con.execute('SELECT 1 FROM heavy_job WHERE task=? AND job_id=?', (task, job_id)).fetchone(), 'WRONG_JOB_OWNER')
                con.execute('DELETE FROM heavy_job WHERE task=? AND job_id=?', (task, job_id))
                con.execute('UPDATE jobs SET status=? WHERE job_id=?', ('RELEASED', job_id))
            state['last_job'] = {'id': job_id, 'action': action}
            return state
        return self._change(task, event_id, 'job:' + action, job_id, apply)

    def retrospective_packet(self, task):
        """Read-only even if the task is exhausted; never authorizes a worker."""
        with closing(self.connect()) as con:
            state = self._state(con,task)
            return retro.packet(con,state)

    def migrate_retrospective(self, task, decision, reconciliation, event_id):
        """Explicit reviewed policy migration; never updates native/planning pins."""
        rc.binding(self.root,decision)
        require(reconciliation.get('evidence') and reconciliation.get('coverage') and
                reconciliation.get('unknowns'), 'RETRO_MIGRATION_RECORD_REQUIRED')
        bindings(self.root,reconciliation['evidence'])
        def apply(con):
            state=self._state(con,task)
            require(state['route']=='production','RETRO_PRODUCTION_ONLY')
            require(not con.execute('SELECT 1 FROM heavy_job').fetchone(),'JOB_STILL_ACTIVE')
            require(reconciliation.get('state_digest')==pk.digest(self._public(state)), 'RETRO_MIGRATION_STALE')
            previous=retro.snapshot(con,task)
            require(previous['version'] != retro.VERSION or previous['engine'] != retro.engine(), 'RETRO_ALREADY_INITIALIZED')
            retro.append(con,task,'policy:'+event_id,'initialize',dict(version=retro.VERSION,engine=retro.engine(),
                         decision=decision,reconciliation=reconciliation))
            if state.get('brief'):
                retro.plan(con,state,'migration-plan:'+event_id,state['brief'],self.root)
            retro.auto_outcome(con,state,'migration-evidence:'+event_id,
                [dict(requirement='__migration__',status='UNKNOWN',observation='Reconcile retained history and unknowns before native continuation.')],
                origin='migration',evidence=reconciliation['evidence'])
            return state
        return self._change(task,event_id,'migrate_retrospective',[decision,reconciliation],apply)

    def _retrospective_apply(self, con, state, action, data, event_id):
        require(state['route']=='production','RETRO_PRODUCTION_ONLY')
        retro.fresh(con,state)
        if action=='outcome':
            require(data.get('evidence'), 'RETRO_EVIDENCE_REQUIRED')
            bindings(self.root,data['evidence'])
            from . import reference_staging527 as staging
            historical=staging.historical_outcome_state(self.root,con,state,data)
            retro.outcome(con,historical,event_id,data)
        elif action=='response': retro.response(self.root,con,state,event_id,data['key'],data['response'])
        elif action=='admit':
            self._fresh(state)
            require(not con.execute('SELECT 1 FROM heavy_job WHERE task=?',(state['task'],)).fetchone(),'JOB_STILL_ACTIVE')
            retro.admit(self.root,con,state,event_id,data['key'],data['challenge'])
        elif action=='evaluate':
            retro.evaluate(self.root,con,state,event_id,data['key'],data['evaluation'])
            from . import production_governance as gov
            gov.capture_effect(con,state,event_id,data)
        elif action=='supersede_scope': retro.supersede_scope(self.root,con,state,event_id,data)
        else: retro.proof(self.root,con,state,event_id,data)

    def retrospective(self, task, action, data, event_id):
        """Source-bound internal analysis API. No stage or correction reset."""
        require(action in {'outcome','response','admit','evaluate','proof','supersede_scope'}, 'RETRO_ACTION')
        def apply(con):
            state = self._state(con, task)
            self._retrospective_apply(con,state,action,data,event_id)
            if state['stage'] in STAGES: self._stage(state,state['stage'])
            return state
        return self._change(task,event_id,'retrospective:'+action,data,apply)

    def note_unmeasured_historical_scope(self, task, brief, outcome_event, evidence, event_id, *, keys=None):
        """Close a missing meta-scope observation, never award a historical PASS.

        A completed older plan can have real outcomes but no __requirements__
        observation. Replanning must not fabricate an old-plan result or leave
        its meta intervention permanently unresolvable. Require the exact old
        brief and an actual same-plan outcome; record only NOT_TESTED.
        """
        rc.binding(self.root, brief)
        bindings(self.root, evidence)
        require(bool(evidence), 'HISTORICAL_SCOPE_EVIDENCE')
        old = pk.read_json(self.root, brief['path'])
        digest = pk.digest(old)
        asked=['__requirements__'] if keys is None else keys
        require(isinstance(asked,list) and bool(asked) and len(set(asked))==len(asked) and all(nonempty(k) for k in asked),'HISTORICAL_SCOPE_KEYS')
        def apply(con):
            state = self._state(con, task)
            value = retro.fresh(con, state)
            require(digest != pk.digest(state.get('brief')), 'HISTORICAL_SCOPE_CURRENT_PLAN')
            history = retro.events(con, task)
            actual = next((e for e in history if e['id'] == outcome_event and e['kind'] == 'outcome'), None)
            require(actual is not None and actual['data']['plan'] == digest,
                    'HISTORICAL_SCOPE_NO_ACTUAL_OUTCOME')
            pending={x['key'] for x in value['interventions'].values() if x['plan']==digest and
                     x['effect_required'] and 'result' not in x and x['key'] in asked}
            require(pending==set(asked),'HISTORICAL_SCOPE_NO_OPEN_TRIAL')
            # Never overwrite a measured historical outcome with NOT_TESTED.
            for event in history:
                if event['kind']=='outcome' and event['data'].get('plan')==digest:
                    require(not any(x.get('requirement') in asked for x in event['data'].get('observations',[])),
                            'HISTORICAL_SCOPE_ALREADY_MEASURED')
            from copy import deepcopy
            scoped = deepcopy(state)
            scoped['brief'] = old
            retro.outcome(con, scoped, event_id + ':observation', dict(
                role='technical', attempt='historical-scope:' + outcome_event,
                observations=[dict(requirement=key,status='NOT_TESTED',
                                   observation='This exact historical trial was not measured before replanning; no success or failure inferred.') for key in asked],
                evidence=dict(evidence, exact_historical_brief=brief),
                historical_source_outcome=outcome_event))
            return state
        return self._change(task, event_id, 'note_unmeasured_historical_scope',
                            ([brief,outcome_event,evidence] if keys is None else [brief,outcome_event,evidence,asked]), apply)

    def note_undispatched_historical_plan506(self, task, brief, cycle, evidence, event_id):
        """Record NOT_TESTED only for an admitted plan that never reached native.

        Retains counters, authority, failures and the current stage. An existing
        native reservation, outcome or candidate vetoes this narrow bookkeeping
        repair; artistic success and recovery authority cannot be created here.
        """
        rc.binding(self.root,brief);bindings(self.root,evidence)
        require(evidence and type(cycle) is int,'UNDISPATCHED506_EVIDENCE')
        old=pk.read_json(self.root,brief['path']);digest=pk.digest(old)
        def apply(con):
            state=self._state(con,task);value=retro.fresh(con,state)
            require(0<=cycle<state['cycle'] and digest!=pk.digest(state.get('brief')),'UNDISPATCHED506_NOT_HISTORICAL')
            require(not con.execute('SELECT 1 FROM heavy_job').fetchone(),'JOB_STILL_ACTIVE')
            require(not con.execute('SELECT 1 FROM native_runs WHERE task=? AND cycle=?',(task,cycle)).fetchone(),'UNDISPATCHED506_NATIVE_EXISTS')
            admitted=[]
            for (encoded,) in con.execute('SELECT state FROM events WHERE task=? AND json_extract(state,\'$.cycle\')=? AND json_extract(state,\'$.stage\')=\'EXECUTING\'',(task,cycle)):
                prior=json.loads(encoded)
                if pk.digest(prior.get('brief'))==digest:admitted.append(prior)
            require(admitted and not any(x.get('candidate') or x.get('review') or x.get('builder_record') for x in admitted),'UNDISPATCHED506_NO_CLEAN_ADMISSION')
            require(not any(e['kind']=='outcome' and e['data'].get('plan')==digest for e in retro.events(con,task)),'UNDISPATCHED506_OUTCOME_EXISTS')
            keys=sorted({x['key'] for x in value['interventions'].values() if x['plan']==digest and x['effect_required'] and 'result' not in x})
            require(keys,'UNDISPATCHED506_NO_OPEN_TRIAL')
            from copy import deepcopy
            scoped=deepcopy(state);scoped['brief']=old
            retro.outcome(con,scoped,event_id+':observation',dict(role='technical',attempt='undispatched506:'+str(cycle),observations=[dict(requirement=k,status='NOT_TESTED',observation='Canonical plan admitted, but zero native reservations, candidates and measured outcomes. Dispatch failed before launch; no artistic success/failure inferred.') for k in keys],evidence=dict(evidence,exact_historical_brief=brief),historical_cycle=cycle))
            return state
        return self._change(task,event_id,'note_undispatched_historical_plan506',[brief,cycle,evidence],apply)

    def retrospective_batch(self, task, items, event_id):
        """Atomic shared-response processing; each original item/event survives."""
        require(isinstance(items,list) and 0 < len(items) <= 32,'RETRO_BATCH_BOUND397')
        require(len({i['id'] for i in items})==len(items),'RETRO_BATCH_DUPLICATE397')
        require(all(i.get('action') in {'outcome','response','admit','evaluate','proof','supersede_scope'}
                    and nonempty(i.get('id')) and isinstance(i.get('data'),dict) for i in items),'RETRO_BATCH_ITEM397')
        def apply(con):
            state=self._state(con,task)
            for i in items: self._retrospective_apply(con,state,i['action'],i['data'],i['id'])
            if state['stage'] in STAGES: self._stage(state,state['stage'])
            return state
        return self._change(task,event_id,'retrospective_batch397',items,apply)

    def governance(self, task, action, data, event_id):
        """Trusted administrative API, not a model stage or allowance reset.

        Governance events are append-only in the canonical controller database;
        metadata does not copy megabytes of historical brief into every event.
        """
        from . import production_governance as gov
        require(action in {'node', 'migrate', 'scope_review', 'retire', 'invalidate',
                           'exception', 'rebind', 'allocation', 'task_allocation', 'profile', 'milestone',
                           'feature_scope438','checkpoint_enroll','checkpoint_reallocate','checkpoint_open','checkpoint_close',
                           'checkpoint_investment','checkpoint_advance_unit'}, 'GOV397_ACTION')
        with self.transaction() as con:
            state = self._public(self._state(con, task))
            request_digest=pk.digest(dict(task=task,action=action,data=data))
            prior=con.execute('SELECT digest FROM governance_requests397 WHERE event_id=?',(event_id,)).fetchone()
            if prior:
                require(prior[0]==request_digest,'GOV397_REQUEST_ID_CONFLICT')
                value=gov.snapshot(con)
                return gov.task_progress(value,task) if task in value['tasks'] else {'registered':True}
            if action.startswith('checkpoint_'):
                gov.checkpoints.record(self.root,con,state,event_id,action,data)
            elif action == 'node': gov.define_node(self.root, con, event_id, data)
            elif action == 'migrate': gov.migrate(self.root, con, state, event_id, data)
            elif action == 'scope_review': gov.scope_review(self.root, con, state, event_id, data)
            elif action == 'retire': gov.retire(self.root, con, event_id, data)
            elif action == 'exception': gov.authorize_exception(self.root, con, state, event_id, data)
            elif action == 'rebind': gov.rebind(self.root, con, state, event_id, data)
            elif action == 'allocation': gov.amend_limit(self.root, con, event_id, data)
            elif action == 'task_allocation': gov.amend_task_allocation(self.root, con, state, event_id, data)
            elif action == 'profile': gov.amend_profile(self.root, con, state, event_id, data)
            elif action == 'milestone': gov.milestone(self.root, con, event_id, data)
            elif action == 'feature_scope438': gov.reconcile_feature_scope(self.root,con,state,event_id,data)
            else:
                rc.binding(self.root, data['authority'])
                require(nonempty(data.get('reason')), 'GOV397_INVALIDATION_REASON')
                gov.append(con, event_id, 'invalidate', data)
            con.execute('INSERT INTO governance_requests397 VALUES(?,?)',(event_id,request_digest))
            value = gov.snapshot(con)
            return gov.task_progress(value, task) if task in value['tasks'] else {'registered': True}

    def governance_status(self, task, *, full=False):
        from . import production_governance as gov
        with closing(self.connect()) as con:
            s = gov.snapshot(con, full=full)
        return gov.task_progress(s, task)

    def handoff438(self, task, reason, evidence, event_id, *, independent_actions=()):
        """Supported-interface check plus a required procedural chat receipt.

        It cannot intercept arbitrary assistant messages or infer artistic truth.
        """
        from .failure_recovery438 import handoff
        from . import production_governance as gov
        from .native_admission import Bridge
        for item in evidence.values(): rc.binding(self.root,item)
        state=self.state(task);bridge=Bridge(self);runs=bridge.runs(state)
        progress=self.governance_status(task)
        gov.checkpoints.before_handoff(progress,reason)
        from . import ordered_units555, parent_handoff554
        parent_handoff554.validate(self.root, state, reason, progress, evidence)
        with closing(self.connect()) as con:
            ordered_units555.before_handoff(self.root,con,state,reason)
        pending=list(independent_actions)
        if progress['remaining'] and not progress['blocked_features'] and not progress['retirement']:
            for step in state.get('planning_artifacts',{}).get('STRATEGIZING',{}).get('steps',[]):
                if step['id'] in runs:continue
                if all(d in runs and (bridge.review(runs[d]['id']) or {}).get('verdict')=='PASS'
                       for d in step['depends_on']):pending.append(step['id'])
        complete=state['stage']=='COMPLETE'
        director_av=state['stage'] in {'READY_FOR_DIRECTOR','READY_FOR_DIRECTOR_AV'}
        pass_reviews=[]
        if reason in {'director_review','material_decision'}:
            proposals=[pk.read_json(self.root,b['path']) for b in evidence.values() if b['path'].endswith('.json')]
            from . import reference_staging527 as staging
            with closing(self.connect()) as con:
                staging.handoff(self.root, con, state, reason, proposals)
            if reason=='director_review':
                from . import quality_readiness511 as quality
                with closing(self.connect()) as con:
                    if quality.policy(self.root, con):
                        require(any(x.get('status') in {'AWAITING_DIRECTOR_AV', 'AWAITING_DIRECTOR_PHASE_AV',
                                                       'AWAITING_DIRECTOR_STATIC_REVIEW', 'AWAITING_DIRECTOR_WORK_PACKAGE'} for x in proposals),
                                'QUALITY511_REGISTERED_REVIEW_PROPOSAL_REQUIRED')
                # Director456: every newly submitted video needs frame-exact
                # review metadata. Historical receipts/files remain unchanged.
                from .review_metadata456 import validate_queue
                for proposal in proposals:
                    if proposal.get('status') in {'AWAITING_DIRECTOR_AV','AWAITING_DIRECTOR_PHASE_AV',
                                                    'AWAITING_DIRECTOR_STATIC_REVIEW','AWAITING_DIRECTOR_WORK_PACKAGE'}:
                        from . import pass_review
                        with closing(self.connect()) as con:
                            summary=pass_review.validate(self.root,con,state,proposal)
                        if summary is not None:
                            pass_reviews.append(summary)
                    if proposal.get('status') == 'AWAITING_DIRECTOR_WORK_PACKAGE':
                        from .standing_authority528 import validate_queue as standing_queue
                        with closing(self.connect()) as con:
                            standing_queue(self.root, con, state, proposal)
                        director_av = True
                        continue
                    if proposal.get('status') == 'AWAITING_DIRECTOR_STATIC_REVIEW':
                        from . import output_review485
                        with closing(self.connect()) as con:
                            if proposal.get('ordered_static555') is True:
                                ordered_units555.validate_static_queue(self.root, con, state, proposal)
                            else:
                                output_review485.validate_static_queue494(self.root, con, state, proposal)
                        director_av=True  # Pending human static judgment, never art promotion.
                    elif proposal.get('status') == 'AWAITING_DIRECTOR_AV':
                        validate_queue(self.root, proposal)
                        from . import outcome_review463 as outcome
                        outcome.handoff(self.root, state['brief'], proposal)
                    elif proposal.get('status') == 'AWAITING_DIRECTOR_PHASE_AV':
                        validate_queue(self.root, proposal)
                        from . import outcome_review463 as outcome
                        outcome.phase_handoff(self.root, state['brief'], proposal)
                        director_av=True  # Human judgment pending, no artistic proof.
                    if proposal.get('status') in {'AWAITING_DIRECTOR_AV','AWAITING_DIRECTOR_PHASE_AV'}:
                        from . import output_review485
                        with closing(self.connect()) as con:
                            output_review485.validate_scoped_queue(self.root, con, state, proposal)
                director_av=director_av or any(x.get('status')=='AWAITING_DIRECTOR_AV' and
                    not x.get('open_visible_defects',[]) and x.get('candidate') for x in proposals)
            else:
                require(any(x.get('owner')=='director' and x.get('consequence') and
                    len(x.get('alternatives',[]))>=2 and x.get('recommendation') for x in proposals),
                    'HANDOFF438_MATERIAL_DECISION_EVIDENCE')
        if reason != 'director_review':
            from . import pass_review
            with closing(self.connect()) as con:
                summary=pass_review.other_handoff(self.root,con,state,reason,evidence)
            if summary is not None:
                pass_reviews.append(summary)
        result=handoff(reason,progress,evidence=evidence,internal_actions=pending,
                       complete=complete,director_av=director_av)
        result.update(task=task,cycle=state['cycle'],progress=progress)
        if pass_reviews:result['review_results']=pass_reviews
        with self.transaction() as con:
            con.execute('CREATE TABLE IF NOT EXISTS handoff_receipts438 (id TEXT PRIMARY KEY,payload TEXT NOT NULL)')
            encoded=json.dumps(result,sort_keys=True)
            old=con.execute('SELECT payload FROM handoff_receipts438 WHERE id=?',(event_id,)).fetchone()
            require(not old or old[0]==encoded,'HANDOFF438_ID_CONFLICT')
            if not old:con.execute('INSERT INTO handoff_receipts438 VALUES(?,?)',(event_id,encoded))
        return result

    def production_scorecard(self, *, window=10):
        """Read-only canonical investment + explicitly captured operating data."""
        from . import production_scorecard401 as scorecard
        events = []
        ledger = self.root / '.runtime/experiment-ops.sqlite3'
        if ledger.exists():
            with closing(sqlite3.connect('file:' + str(ledger) + '?mode=ro', uri=True)) as con:
                events = [json.loads(r[0]) for r in con.execute('SELECT payload FROM events ORDER BY seq')]
        with closing(self.connect()) as con:
            return scorecard.build(con, operating_events=events, window=window, root=self.root)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd())
    parser.add_argument('--database', default='.runtime/factory-entry.sqlite3')
    parser.add_argument('command', choices=['status', 'events', 'retrospective', 'governance', 'scorecard'])
    parser.add_argument('--task')
    parser.add_argument('--window', type=int, default=10)
    args = parser.parse_args(argv)
    try:
        controller = Controller(args.root, args.database)
        require(args.task is not None or args.command == 'scorecard', 'TASK_REQUIRED')
        value = (controller.production_scorecard(window=args.window) if args.command=='scorecard' else
                 controller.governance_status(args.task) if args.command=='governance' else
                 controller.state(args.task) if args.command == 'status' else
                 controller.retrospective_packet(args.task) if args.command == 'retrospective' else controller.events(args.task))
        print(json.dumps(value, indent=2))
        return 0
    except (Blocked, rc.Blocked, pk.KnowledgeError, OSError, ValueError, KeyError, TypeError) as e:
        print(json.dumps({'blocked': True, 'error': str(e)}))
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
