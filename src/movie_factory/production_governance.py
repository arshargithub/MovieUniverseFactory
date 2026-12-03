"""397: canonical effort/proof/retirement events; no dispatch or artistic oracle.

Only the trusted Controller writes these events. Derived state is never accepted
from a model packet. Cached replay is disposable and checked against its ledger.
"""
from . import progress_checkpoints as checkpoints
from copy import deepcopy
import json
from . import production_knowledge as pk
from . import review_control as rc

VERSION = 1
DEFAULTS = {'review_after': 10, 'stop_after': 20, 'context_bytes': 24576}


def need(ok, message):
    if not ok:
        from .production_workflow import Blocked
        raise Blocked('GOV397_' + message)


def install(con):
    con.executescript('''
      CREATE TABLE IF NOT EXISTS governance_events397 (
        seq INTEGER PRIMARY KEY, event_id TEXT UNIQUE NOT NULL,
        kind TEXT NOT NULL, payload TEXT NOT NULL, digest TEXT NOT NULL);
      CREATE TRIGGER IF NOT EXISTS governance397_no_update BEFORE UPDATE ON governance_events397
        BEGIN SELECT RAISE(ABORT,'immutable governance'); END;
      CREATE TRIGGER IF NOT EXISTS governance397_no_delete BEFORE DELETE ON governance_events397
        BEGIN SELECT RAISE(ABORT,'immutable governance'); END;
      CREATE TABLE IF NOT EXISTS governance_cache397 (
        slot INTEGER PRIMARY KEY CHECK(slot=1), seq INTEGER, state TEXT, digest TEXT);
      CREATE TABLE IF NOT EXISTS governance_requests397 (
        event_id TEXT PRIMARY KEY, digest TEXT NOT NULL);
      CREATE TRIGGER IF NOT EXISTS governance_requests397_no_update BEFORE UPDATE ON governance_requests397
        BEGIN SELECT RAISE(ABORT,'immutable governance request'); END;
      CREATE TRIGGER IF NOT EXISTS governance_requests397_no_delete BEFORE DELETE ON governance_requests397
        BEGIN SELECT RAISE(ABORT,'immutable governance request'); END;
    ''')


def empty():
    return dict(version=VERSION, sequence=0, nodes={}, tasks={}, cycles={}, proofs={},
                retirements={}, exceptions={}, reviews={}, effects={}, regressions={})


def replay(history, base=None):
    s = deepcopy(base) if base is not None else empty()
    for e in history:
        need(e['seq'] == s['sequence'] + 1, 'EVENT_SEQUENCE')
        need(pk.digest({'kind': e['kind'], 'data': e['data']}) == e['digest'], 'EVENT_CORRUPT')
        # Derived nodes/tasks can later change; never mutate the input event
        # objects and then misdiagnose a second replay as ledger corruption.
        d, k = deepcopy(e['data']), e['kind']
        if k == 'node':
            need(d['id'] not in s['nodes'], 'NODE_EXISTS')
            s['nodes'][d['id']] = d
        elif k == 'migration':
            need(d['task'] not in s['tasks'], 'TASK_ALREADY_MIGRATED')
            s['tasks'][d['task']] = d
        elif k.startswith('checkpoint_'):
            checkpoints.replay(s,k,d)
        elif k == 'cycle':
            need(d['id'] not in s['cycles'], 'DUPLICATE_CYCLE')
            s['cycles'][d['id']] = dict(d, completed=False, reserved_sequence=e['seq'])
            if d.get('checkpoint_window'):
                s['checkpoint_tasks'][d['task']]['spent_since_review'] += 1
        elif k == 'cycle_result':
            need(d['id'] in s['cycles'], 'UNRESERVED_CYCLE_RESULT')
            s['cycles'][d['id']].update(completed=True, result=d['status'])
        elif k == 'proof':
            need(d['id'] not in s['proofs'], 'DUPLICATE_PROOF')
            s['proofs'][d['id']] = dict(d, valid=True, qualified_sequence=e['seq'])
        elif k == 'invalidate':
            need(d['proof'] in s['proofs'], 'UNKNOWN_PROOF')
            s['proofs'][d['proof']]['valid'] = False
        elif k == 'regression':
            s['regressions'][d['task']+':'+d['feature']]=d['cycle']
            s.setdefault('regression_sequence',{})[d['task']+':'+d['feature']]=e['seq']
        elif k == 'retire':
            s['retirements'][d['node']] = d
        elif k == 'exception':
            need(d['id'] not in s['exceptions'], 'EXCEPTION_REUSED')
            s['exceptions'][d['id']] = d
        elif k == 'scope_review':
            s['reviews'][d['task']] = dict(d, recorded_sequence=e['seq'])
        elif k == 'rebind':
            s['tasks'][d['task']]['node'] = d['node']
        elif k == 'node_limit':
            s['nodes'][d['node']]['limit'] = d['limit']
        elif k == 'task_allocation':
            s['tasks'][d['task']]['remaining_allocation'] = d['allocation']
        elif k == 'task_profile':
            s['tasks'][d['task']]['profile'] = d['profile']
            s['tasks'][d['task']]['profile_authority'] = d['authority']
        elif k == 'feature_scope438':
            task=s['tasks'][d['task']]
            task.setdefault('scope_history438',[]).append(dict(features=task['features'],
                historical_age=task['historical_age'],authority=task['authority']))
            task.update(features=d['features'],historical_age=d['historical_floor'],
                        scope438=dict(d,recorded_sequence=e['seq']))
        elif k == 'milestone':
            s['nodes'][d['node']]['completion_proofs'] = d['proofs']
        elif k == 'effect':
            # A per-finding record cannot count the same experiment several times.
            key = d['experiment'] + ':' + d['feature'] + ':' + d['requirement']
            prior = s['effects'].get(key)
            need(prior is None or prior == d, 'CONFLICTING_EFFECT')
            s['effects'][key] = d
        else:
            need(False, 'UNKNOWN_EVENT')
        s['sequence'] = e['seq']
    return s


def history(con, after=0):
    return [dict(seq=r[0], kind=r[1], data=json.loads(r[2]), digest=r[3]) for r in con.execute(
        'SELECT seq,kind,payload,digest FROM governance_events397 WHERE seq>? ORDER BY seq', (after,))]


def snapshot(con, *, full=False):
    if full:
        return replay(history(con))
    row = con.execute('SELECT seq,state,digest FROM governance_cache397 WHERE slot=1').fetchone()
    if row:
        s = json.loads(row[1])
        need(s['sequence'] == row[0] and pk.digest(s) == row[2], 'CACHE_CORRUPT_FULL_REPLAY_REQUIRED')
        end = con.execute('SELECT COALESCE(MAX(seq),0) FROM governance_events397').fetchone()[0]
        need(row[0] <= end, 'CACHE_AHEAD_OF_LEDGER')
        if any('recorded_sequence' not in v for v in s['reviews'].values()):
            # Pre401 derived reviews lack ledger ordering. Recover from the
            # immutable oracle; never invent an order or mutate old events.
            return replay(history(con))
    else:
        s = empty()
    return replay(history(con, s['sequence']), s)


def append(con, ident, kind, data):
    need(isinstance(ident, str) and ident.strip(), 'EVENT_ID')
    digest = pk.digest({'kind': kind, 'data': data})
    old = con.execute('SELECT digest FROM governance_events397 WHERE event_id=?', (ident,)).fetchone()
    if old:
        need(old[0] == digest, 'EVENT_ID_CONFLICT')
        return snapshot(con)
    s = snapshot(con)
    cur = con.execute('INSERT INTO governance_events397(event_id,kind,payload,digest) VALUES(?,?,?,?)',
                      (ident, kind, json.dumps(data, sort_keys=True), digest))
    s = replay([dict(seq=cur.lastrowid, kind=kind, data=data, digest=digest)], s)
    con.execute('INSERT OR REPLACE INTO governance_cache397 VALUES(1,?,?,?)',
                (s['sequence'], json.dumps(s, sort_keys=True), pk.digest(s)))
    return s


def descendants(s, node):
    result = {node}
    while True:
        nxt = result | {k for k, v in s['nodes'].items() if v.get('parent') in result}
        if nxt == result:
            return result
        result = nxt


def ancestors(s, node):
    out = []
    while node is not None:
        need(node in s['nodes'] and node not in out, 'NODE_LINEAGE')
        out.append(node)
        node = s['nodes'][node].get('parent')
    return out


def integer(value, minimum=0):
    return type(value) is int and value >= minimum


def define_node(root, con, ident, data):
    rc.binding(root, data['authority'])
    s = snapshot(con)
    need(isinstance(data.get('id'), str) and data['id'], 'NODE_ID')
    need(data.get('kind') in {'release', 'milestone', 'capability', 'family'}, 'NODE_KIND')
    need(data.get('limit') is None or integer(data['limit']), 'NODE_LIMIT')
    need(data.get('limit') is not None or data['kind'] == 'release', 'FINITE_CHILD_ALLOCATION')
    need(isinstance(data.get('purpose'), str) and data['purpose'].strip(), 'NODE_PURPOSE')
    if 'weight' in data:
        import math
        need(type(data['weight']) in {int, float} and math.isfinite(data['weight']) and data['weight'] >= 0, 'NODE_WEIGHT')
    if data.get('parent') is not None:
        need(data['parent'] in s['nodes'], 'MISSING_PARENT')
        parent = s['nodes'][data['parent']]
        need(parent['kind'] == {'milestone':'release','capability':'milestone','family':'capability'}.get(data['kind']), 'NODE_HIERARCHY')
        need(parent['limit'] is not None, 'PARENT_ENVELOPE_UNSET')
        assigned = sum(n['limit'] for n in s['nodes'].values() if n.get('parent') == data['parent'])
        need(assigned + data['limit'] <= parent['limit'], 'PARENT_OVERALLOCATED')
        if data['kind'] == 'milestone' and 'weight' in parent:
            assigned_weight = sum(n.get('weight',0) for n in s['nodes'].values() if n.get('parent') == data['parent'])
            need(assigned_weight + data.get('weight',0) <= parent['weight'], 'PARENT_WEIGHT_OVERALLOCATED')
    else:
        need(data['kind'] == 'release', 'ROOT_KIND')
    return append(con, ident, 'node', data)


def migrate(root, con, state, ident, data):
    rc.binding(root, data['authority'])
    need(not con.execute('SELECT 1 FROM heavy_job').fetchone(), 'ACTIVE_JOB')
    need(data.get('state_digest') == pk.digest(state), 'MIGRATION_STALE')
    need(data.get('task') == state['task'], 'MIGRATION_TASK')
    need(data.get('baseline_slots') == state['cycle'], 'BASELINE_COUNTER')
    need(data.get('original_limit') == state['max_corrections'], 'BASELINE_LIMIT')
    need(isinstance(data.get('features'), list) and data['features'] and
         len(set(data['features'])) == len(data['features']), 'FEATURE_IDENTITY')
    need(set(data.get('historical_age', {})) == set(data['features']) and
         all(integer(n) for n in data['historical_age'].values()), 'HISTORY_COVERAGE')
    need(isinstance(data.get('history_evidence'), dict) and data['history_evidence'], 'HISTORY_EVIDENCE')
    for b in data['history_evidence'].values(): rc.binding(root, b)
    need(isinstance(data.get('unknowns'), list), 'UNKNOWN_CAPTURE')
    profile=data.get('profile',{})
    need(set(profile)==set(DEFAULTS) and all(integer(v,1) for v in profile.values()) and
         profile['review_after']<profile['stop_after'], 'INVALID_PROFILE')
    if profile!=DEFAULTS:
        rc.binding(root,data['profile_authority'])
        approved=pk.read_json(root,data['profile_authority']['path'])
        need(approved.get('decision')=='approve_governance_profile' and
             approved.get('task')==state['task'] and approved.get('profile')==profile,'UNAPPROVED_PROFILE')
        rc.binding(root,approved['human_source'])
    s = snapshot(con)
    node = data.get('node')
    need(node in s['nodes'], 'MIGRATION_NODE')
    capability=next(n for n in ancestors(s,node) if s['nodes'][n]['kind']=='capability')
    siblings=[t for t in s['tasks'].values() if capability in ancestors(s,t['node'])]
    need(not siblings or set(data['features'])==set(siblings[0]['features']), 'CAPABILITY_FEATURE_IDENTITY_CHANGED')
    need(integer(data.get('remaining_allocation')), 'FINITE_TASK_ALLOCATION')
    need(data['remaining_allocation'] <= max(0, state['max_corrections'] - state['cycle']),
         'MIGRATION_CANNOT_GRANT_CYCLES')
    assigned=sum(t['remaining_allocation'] for t in s['tasks'].values() if t['node']==node)
    need(assigned+data['remaining_allocation']<=s['nodes'][node]['limit'],'TASK_ALLOCATION_OVER_FAMILY')
    need(data.get('lane','production') in {'production','engineering','workflow_admin'},'TASK_LANE')
    data = dict(data, lane=data.get('lane','production'),baseline_cycle=state['cycle'], baseline_stage=state['stage'])
    return append(con, ident, 'migration', data)


def task_progress(s, task):
    need(task in s['tasks'], 'MIGRATION_REQUIRED')
    t = s['tasks'][task]
    cycles = [v for v in s['cycles'].values() if v['task'] == task]
    capability=next(n for n in ancestors(s,t['node']) if s['nodes'][n]['kind']=='capability')
    peers={k:v for k,v in s['tasks'].items() if capability in ancestors(s,v['node'])}
    lineage_cycles=[v for v in s['cycles'].values() if v['task'] in peers]
    # Projection only: original cycles, charges, proofs and old feature labels stay immutable.
    scope=t.get('scope438')
    if scope:
        lineage_cycles=[dict(v,features=scope['cycle_features'][v['id']])
                        if v['id'] in scope['cycle_features'] else v for v in lineage_cycles]
    ages = {f:max(x['historical_age'].get(f,0) for x in peers.values()) for f in t['features']}
    result_ages = dict(ages)
    artistic_ages = dict(ages)
    proof_stamps={}
    for f in t['features']:
        cutoff=max(s.get('regression_sequence',{}).get(k+':'+f,-1) for k in peers)
        valid = [v for v in s['proofs'].values() if v['task'] in peers and
                 v['feature'] == f and v['valid'] and
                 v['qualified_sequence']>cutoff]
        if valid:
            # IDs carry task-local cycle counters; ledger order supplies global time.
            latest=max(valid,key=lambda v:v['qualified_sequence']);proof_stamps[f]=latest['id']
            affected = [c for c in lineage_cycles if f in c['features'] and
                        c['reserved_sequence'] > latest['qualified_sequence']]
            ages[f] = len(affected)
            result_ages[f] = sum(c['completed'] for c in affected)
            artistic_ages[f] = sum(c.get('result') in ('PASS','FAIL') for c in affected)
        else:
            proof_stamps[f]='historical-baseline'
            ages[f] += sum(f in c['features'] for c in lineage_cycles)
            result_ages[f] += sum(c['completed'] and f in c['features'] for c in lineage_cycles)
            artistic_ages[f] += sum(c.get('result') in ('PASS','FAIL') and f in c['features'] for c in lineage_cycles)
    effects = [e for e in s['effects'].values() if e['task'] in peers and e['result'] != 'effective']
    failures = {f: len({e['experiment'] for e in effects if e['feature'] == f}) for f in t['features']}
    r = s['reviews'].get(task)
    if r:
        failures = {f: max(0, n - r['effect_counts'].get(f, 0)) for f, n in failures.items()}
    line = ancestors(s, t['node'])
    used = {}
    for n in line:
        below = descendants(s, n)
        used[n] = sum(1 for c in s['cycles'].values() if c['node'] in below)
    # Investment is capability-wide. A newly named peer must neither reset its
    # age nor repeat a still-current capability review on every reservation.
    investment = max((v for k,v in s['reviews'].items() if k in peers),
                     key=lambda v:v.get('recorded_sequence',0), default=None)
    due=[f for f,n in ages.items() if n>=t['profile']['review_after'] and
         (not investment or investment.get('proof_stamps',{}).get(f)!=proof_stamps[f] or
          investment.get('reviewed_ages',{}).get(f,-1)<(n//t['profile']['review_after'])*t['profile']['review_after'])]
    decision=('STOP_AND_REALLOCATE' if any(n in s['retirements'] for n in line) or any(
        n>=t['profile']['stop_after'] for n in artistic_ages.values()) else
        'REASSESS' if due or any(n>=2 for n in failures.values()) else
        'ALLOCATION_EXHAUSTED' if len(cycles)>=t['remaining_allocation'] else 'CONTINUE_WITHIN_AUTHORITY')
    legacy_decision = decision
    checkpoint = checkpoints.status(s,task) if checkpoints.eligible(s,task) else None
    if checkpoint and not any(n in s['retirements'] for n in line):
        decision = {'continue':'CONTINUE_WITHIN_AUTHORITY', 'select_window':'SELECT_CHECKPOINT_WINDOW',
                    'judge_window':'JUDGE_CHECKPOINT', 'reassess_regression':'REASSESS',
                    'investment_review':'REASSESS', 'reallocate':'STOP_AND_REALLOCATE',
                    'scoped_targets_met':'SCOPED_TARGETS_MET'}[checkpoint['action']]
        if decision in ('SELECT_CHECKPOINT_WINDOW','CONTINUE_WITHIN_AUTHORITY'):
            if len(cycles)>=t['remaining_allocation'] or any(used[n]>=s['nodes'][n]['limit'] for n in line if s['nodes'][n]['limit'] is not None):
                decision='ALLOCATION_EXHAUSTED'
    blocked = [f for f,n in artistic_ages.items() if n>=t['profile']['stop_after']]
    if checkpoint and checkpoint['action']=='reallocate' and checkpoint['feature'] not in blocked:
        blocked.append(checkpoint['feature'])
    return dict(task=task, decision=decision,legacy_decision=legacy_decision,spent=len(cycles), historical_slots=t['baseline_slots'],
                remaining=max(0, t['remaining_allocation'] - len(cycles)), feature_age=ages,
                completed_result_age=result_ages, artistic_result_age=artistic_ages,
                checkpoint=checkpoint,
                unresolved_cycles=[c['id'] for c in lineage_cycles if not c['completed']],
                ineffective_interventions=failures, lineage=line, ancestor_spent=used,
                retirement=[n for n in line if n in s['retirements']],
                warnings=[f for f, n in ages.items() if n >= t['profile']['review_after']],
                blocked_features=blocked,
                proof_stamps=proof_stamps,investment_review_required=due,
                scope_review_required=any(n >= 2 for n in failures.values()))


def reconcile_feature_scope(root, con, state, ident, data):
    """Explicit human-backed scope projection; never an allowance/proof reset."""
    rc.binding(root,data['authority']);approval=pk.read_json(root,data['authority']['path'])
    need(approval.get('decision')=='approve_feature_scope_reconciliation' and
         approval.get('assignment')==data['assignment'],'SCOPE438_EXACT_APPROVAL')
    rc.binding(root,approval['human_source'])
    a=data['assignment'];s=snapshot(con);task=s['tasks'][state['task']]
    need(not con.execute('SELECT 1 FROM heavy_job').fetchone(),'ACTIVE_JOB')
    need(a['task']==state['task'] and a['governance_digest']==pk.digest(s),'SCOPE438_STALE')
    need(a['old_features']==task['features'] and a['features'] and
         len(set(a['features']))==len(a['features']),'SCOPE438_FEATURES')
    capability=next(n for n in ancestors(s,task['node']) if s['nodes'][n]['kind']=='capability')
    peers={k for k,v in s['tasks'].items() if capability in ancestors(s,v['node'])}
    cycles={k:v for k,v in s['cycles'].items() if v['task'] in peers}
    need(set(a['cycle_features'])==set(cycles) and set(a['cycle_evidence'])==set(cycles),
         'SCOPE438_COMPLETE_HISTORY_REQUIRED')
    for k,features in a['cycle_features'].items():
        need(isinstance(features,list) and set(features)<=set(a['features']),'SCOPE438_CYCLE_FEATURES')
        item=a['cycle_evidence'][k]
        need(item.get('reason') and item.get('binding'),'SCOPE438_CYCLE_EVIDENCE')
        rc.binding(root,item['binding'])
    need(set(a['historical_floor'])==set(a['features']) and
         all(integer(x) for x in a['historical_floor'].values()),'SCOPE438_HISTORY_FLOOR')
    need(a.get('unknowns') and a.get('protected_domains') and a.get('scope_reason'),
         'SCOPE438_LIMITATIONS_REQUIRED')
    need(a['conservation']==dict(original_limit=state['max_corrections'],
         remaining_allocation=task['remaining_allocation'],cycles_digest=pk.digest(s['cycles']),
         proofs_digest=pk.digest(s['proofs']),retirements_digest=pk.digest(s['retirements'])),
         'SCOPE438_CONSERVATION')
    return append(con,ident,'feature_scope438',dict(a,authority=data['authority']))


def guard(con, state, *, operation='construction', allow_existing=False, recipe_digest=None, root=None, recipe_binding=None):
    s = snapshot(con)
    if state['task'] not in s['tasks']:
        need(state.get('mode') != 'local_native', 'MIGRATION_REQUIRED')
        return None  # Explicit offline/frozen historical compatibility; no native authority.
    p = task_progress(s, state['task'])
    if root is not None:
        t=s['tasks'][state['task']]
        rc.binding(root,t['authority'])
        if t.get('profile_authority'):rc.binding(root,t['profile_authority'])
        for b in t['history_evidence'].values():rc.binding(root,b)
        for n in p['lineage']:rc.binding(root,s['nodes'][n]['authority'])
    key = state['task'] + ':' + str(state['cycle'])
    if operation == 'review' and key in s['cycles']:
        return p  # Finish existing evidence at the ceiling; never reserve new work.
    active = s['tasks'][state['task']]['features']
    checkpoint_feature = checkpoints.admission(root,s,state,recipe_binding,recipe_digest,active)
    if checkpoint_feature:
        active=[checkpoint_feature]
    recovery=(state.get('recovery_history') or [{}])[-1]
    recovery_limit = 3
    if (allow_existing and recovery.get('cycle') == state['cycle']
            and recovery.get('startup_allowance') is not None and root is not None):
        from .native_startup_recovery import allowance_limit
        recovery_limit = allowance_limit(root, state, recovery['startup_allowance'])
    if allow_existing and root is not None and recovery.get('recovery528') and recovery.get('cycle') == state['cycle']:
        from .standing_authority528 import active
        need(active(root, con, state), 'STANDING_RECOVERY_EXPIRED')
        rc.binding(root, recovery['recovery528'])
        recovery_limit = state.get('technical_recoveries', 0)
    startup_recovery=(allow_existing and key in s['cycles'] and
        s['cycles'][key].get('result')=='TECHNICAL_FAILURE' and
        (recovery.get('verified_startup_failure') is True or recovery.get('registration_recovery') is True) and recovery.get('cycle')==state['cycle'] and
        1<=state.get('technical_recoveries',0)<=recovery_limit)
    if startup_recovery and root is not None:
        for b in (recovery.get('startup_evidence') or recovery.get('registration_evidence') or {}).values():rc.binding(root,b)
        for b in recovery['recipes']:rc.binding(root,b)
        if recipe_binding is not None:need(recipe_binding in recovery['recipes'],'STARTUP_RECOVERY_RECIPE_CHANGED')
    in_flight = allow_existing and key in s['cycles'] and (not s['cycles'][key]['completed'] or startup_recovery)
    recipe_digests={recipe_digest}
    if recipe_binding is not None:
        need(root is not None and recipe_digest is not None,'RECIPE_ALIAS_BOUNDARY')
        rc.binding(root,recipe_binding)
        need(pk.digest(pk.read_json(root,recipe_binding['path']))==recipe_digest,'RECIPE_ALIAS_DIFFERENT_PAYLOAD')
        recipe_digests.add(recipe_binding['sha256'])
    exceptions = [x for x in s['exceptions'].values() if x['task'] == state['task'] and
                  x['node'] in p['lineage'] and p['spent'] - x['start_spent'] -
                  int(key in s['cycles'] and (not s['cycles'][key]['completed'] or startup_recovery)) < x['limit'] and
                  operation in x['operations'] and (recipe_digest is None or bool(recipe_digests & set(x['recipes'])))]
    exception = exceptions[-1] if exceptions else None
    need(not p['retirement'] or (exception and not checkpoint_feature), 'RETIRED_FOR_PRODUCTION')
    need(not set(active).intersection(p['blocked_features']) or checkpoint_feature or exception or in_flight, 'NO_PROGRESS_STOP_RECOMMEND_REALLOCATION')
    if operation == 'construction':
        need(not set(active).intersection(p['investment_review_required']) or checkpoint_feature or exception or in_flight, 'INVESTMENT_REVIEW_REQUIRED')
        if state.get('brief', {}).get('production_contract397'):
            contract = state['brief']['production_contract397']
            need(contract['family'] == s['tasks'][state['task']]['node'] and
                 contract['capability'] in p['lineage'], 'BRIEF_LINEAGE_CHANGED')
            need({f for v in contract['feature_map'].values() for f in v} == set(s['tasks'][state['task']]['features']),
                 'FEATURE_SCOPE_CHANGED')
        need(not any(p['ineffective_interventions'][f]>=2 for f in active), 'SCOPE_REASSESSMENT_REQUIRED')
        if not (allow_existing and key in s['cycles']):
            need(p['remaining'] > 0, 'TASK_ALLOCATION_EXHAUSTED')
            for n, used in p['ancestor_spent'].items():
                limit = s['nodes'][n]['limit']
                need(limit is not None and used < limit, 'ANCESTOR_ALLOCATION_EXHAUSTED')
    return dict(p,active_features=list(active),checkpoint_lane=bool(checkpoint_feature))


def authorize_exception(root, con, state, ident, data):
    rc.binding(root, data['authority']); approval = pk.read_json(root, data['authority']['path'])
    need(approval.get('decision') == 'approve_governance_exception' and approval.get('task') == state['task']
         and approval.get('assignment') == data['assignment'], 'EXCEPTION_EXACT_APPROVAL')
    rc.binding(root, approval['human_source'])
    a = data['assignment']; s = snapshot(con); p = task_progress(s, state['task'])
    need(a.get('node') in p['lineage'] and integer(a.get('limit'), 1), 'EXCEPTION_SCOPE')
    need(a['limit'] <= p['remaining'] and a.get('acknowledges_retirement') is True, 'EXCEPTION_NO_NEW_ALLOWANCE')
    need(a.get('operations') and set(a['operations']) <= {'construction', 'native_transport',
         'apply_existing_graft', 'key_pose_render', 'motion_preview', 'review'}, 'EXCEPTION_OPERATIONS')
    need(a.get('recipes') and all(isinstance(v, str) and len(v) == 64 for v in a['recipes']), 'EXCEPTION_RECIPE_SCOPE')
    need(a.get('new_variants') is False and a.get('renew_automatically') is False, 'EXCEPTION_NOT_BROAD_RESTART')
    return append(con, ident, 'exception', dict(id=ident, task=state['task'], start_spent=p['spent'],
                  authority=data['authority'], **a))


def rebind(root, con, state, ident, data):
    rc.binding(root, data['authority']); s = snapshot(con); old = s['tasks'][state['task']]['node']
    need(data.get('task') == state['task'] and data.get('node') in s['nodes'], 'REBIND_SCOPE')
    old_cap = next(n for n in ancestors(s, old) if s['nodes'][n]['kind'] == 'capability')
    need(old_cap in ancestors(s, data['node']), 'REBIND_CANNOT_CHANGE_CAPABILITY')
    return append(con, ident, 'rebind', data)


def amend_limit(root, con, ident, data):
    rc.binding(root, data['authority']); approval = pk.read_json(root, data['authority']['path'])
    s = snapshot(con); n = s['nodes'].get(data.get('node'))
    need(n is not None and integer(data.get('limit')), 'LIMIT_SCOPE')
    need(approval.get('decision') == 'approve_governance_allocation' and approval.get('node') == data['node']
         and approval.get('old_limit') == n['limit'] and approval.get('new_limit') == data['limit'], 'LIMIT_EXACT_APPROVAL')
    rc.binding(root, approval['human_source'])
    assigned = sum(x['limit'] for x in s['nodes'].values() if x.get('parent') == data['node'])
    need(data['limit'] >= assigned, 'LIMIT_BELOW_CHILD_RESERVATIONS')
    spent = sum(c['node'] in descendants(s,data['node']) for c in s['cycles'].values())
    need(data['limit'] >= spent, 'LIMIT_CANNOT_REFUND_SPENT_CYCLES')
    if n.get('parent'):
        siblings = sum(x['limit'] for x in s['nodes'].values() if x.get('parent') == n['parent'] and x['id'] != data['node'])
        need(s['nodes'][n['parent']]['limit'] is not None and siblings + data['limit'] <= s['nodes'][n['parent']]['limit'], 'PARENT_OVERALLOCATED')
    return append(con, ident, 'node_limit', data)


def amend_task_allocation(root, con, state, ident, data):
    """Reconcile a separate legitimate cycle grant; never clears failure history."""
    rc.binding(root,data['authority']); approval=pk.read_json(root,data['authority']['path'])
    s=snapshot(con); t=s['tasks'][state['task']]; p=task_progress(s,state['task'])
    need(data.get('task')==state['task'] and integer(data.get('allocation')), 'TASK_ALLOCATION_SCOPE')
    need(approval.get('decision')=='approve_task_allocation' and approval.get('task')==state['task']
         and approval.get('old_allocation')==t['remaining_allocation']
         and approval.get('new_allocation')==data['allocation'], 'TASK_ALLOCATION_EXACT_APPROVAL')
    rc.binding(root,approval['human_source'])
    need(data['allocation']>=p['spent'], 'TASK_ALLOCATION_NO_REFUND')
    available=max(0,state['max_corrections']-state['cycle'])
    # extend_allowance already advances to the first new correction. That slot
    # is authorized but may not yet have a governance reservation. Count it once,
    # only for a pristine extension start; never reopen a spent/failed attempt.
    history=state.get('allowance_history',[])
    if history and state.get('stage')=='BRIEFING' and state.get('planning_step')=='GROUNDING' and not state.get('planning_artifacts'):
        last=history[-1]
        advance=0 if last.get('prior_stage')=='BRIEFING' else 1
        unused=(state['cycle']==last['prior_cycle']+advance and
                state['max_corrections']==last['prior_max_corrections']+last['additional_corrections'] and
                state['task']+':'+str(state['cycle']) not in s['cycles'])
        if unused:available+=1
    need(data['allocation']-p['spent']<=available, 'TASK_ALLOCATION_NO_NEW_ALLOWANCE')
    # Task allocations are cumulative across a rebind; historical reservations
    # remain charged to their original family. Only unspent commitments consume
    # the destination family's remaining budget. Never refund task/global spend.
    siblings=sum(max(0,x['remaining_allocation']-task_progress(s,k)['spent'])
                 for k,x in s['tasks'].items() if k!=state['task'] and x['node']==t['node'])
    family_spent=sum(c['node'] in descendants(s,t['node']) for c in s['cycles'].values())
    need(siblings+data['allocation']-p['spent']<=s['nodes'][t['node']]['limit']-family_spent,
         'TASK_ALLOCATION_OVER_FAMILY')
    return append(con,ident,'task_allocation',data)


def amend_profile(root, con, state, ident, data):
    """Exact Director-backed context-only amendment, no investment changes."""
    rc.binding(root,data['authority']);a=pk.read_json(root,data['authority']['path'])
    s=snapshot(con);t=s['tasks'][state['task']];old=t['profile'];new=data.get('profile',{})
    need(data.get('task')==state['task'] and set(new)==set(DEFAULTS),'PROFILE_TASK_FIELDS')
    if a.get('decision') == 'standing_context_expansion528':
        from .standing_authority528 import context_expansion
        approved = context_expansion(root, data['authority'])
        need(approved['task'] == state['task'] and approved['packet_bytes'] == new['context_bytes']
             and new['context_bytes'] > old['context_bytes'], 'PROFILE_STANDING_SCOPE')
    else:
        need(a.get('decision')=='approve_governance_profile' and a.get('task')==state['task']
             and a.get('prior_profile')==old and a.get('profile')==new,'PROFILE_EXACT_APPROVAL')
        rc.binding(root,a['human_source'])
    need(new['review_after']==old['review_after'] and new['stop_after']==old['stop_after']
         and integer(new['context_bytes'],1) and new['context_bytes']!=old['context_bytes'],'CONTEXT_ONLY_PROFILE_CHANGE')
    need(not con.execute('SELECT 1 FROM heavy_job').fetchone(),'ACTIVE_JOB')
    return append(con,ident,'task_profile',dict(task=state['task'],profile=new,prior_profile=old,authority=data['authority']))


def milestone(root, con, ident, data):
    s = snapshot(con); n = s['nodes'].get(data.get('node'))
    need(n is not None and n['kind'] == 'milestone', 'MILESTONE_SCOPE')
    need(data.get('proofs') and all(p in s['proofs'] and s['proofs'][p]['valid'] for p in data['proofs']), 'MILESTONE_PROOFS')
    features = {s['proofs'][p]['feature'] for p in data['proofs']}
    need(set(n.get('required_features', [])) and set(n['required_features']) <= features, 'MILESTONE_FEATURE_COVERAGE')
    need(all(n['id'] in ancestors(s, s['tasks'][s['proofs'][p]['task']]['node']) for p in data['proofs']), 'MILESTONE_PROOF_LINEAGE')
    rc.binding(root, data['authority'])
    return append(con, ident, 'milestone', data)


def release_progress(s):
    def retained(ident):
        p=s['proofs'][ident];t=s['tasks'][p['task']]
        cap=next(n for n in ancestors(s,t['node']) if s['nodes'][n]['kind']=='capability')
        peers=[k for k,v in s['tasks'].items() if cap in ancestors(s,v['node'])]
        cutoff=max(s.get('regression_sequence',{}).get(k+':'+p['feature'],-1) for k in peers)
        return p['valid'] and p['qualified_sequence']>cutoff
    earned = 0.0
    roots = [n for n in s['nodes'].values() if n['kind']=='release']
    total = sum(n['weight'] for n in roots) if roots and all('weight' in n for n in roots) else None
    for n in s['nodes'].values():
        if n['kind'] != 'milestone': continue
        weight = n.get('weight', 0.0)
        proofs = n.get('completion_proofs', [])
        if proofs and all(retained(p) for p in proofs): earned += weight
    return dict(earned=earned, total_weight=total, fraction=earned/total if total else None,
                note='Qualified milestone scope only; not cycle consumption or the Director394scenario.')


def economics(s, *, baseline_cycles=None, total_envelope=None):
    """Canonical prospective investment plus explicitly conditional394 scenario.

    Unknown historical whole-projectC remains unknown; original task baselines
    are reported separately and never summed as a complete project census.
    """
    need(baseline_cycles is None or integer(baseline_cycles,1),'ECONOMIC_BASELINE')
    need(total_envelope is None or integer(total_envelope,1),'ECONOMIC_ENVELOPE')
    counts={lane:0 for lane in ('production','engineering','workflow_admin')}
    for cycle in s['cycles'].values():counts[s['tasks'][cycle['task']].get('lane','production')]+=1
    total=sum(counts.values())
    milestones={}
    for ident,node in s['nodes'].items():
        if node['kind']!='milestone':continue
        used=sum(c['node'] in descendants(s,ident) for c in s['cycles'].values())
        milestones[ident]=dict(spent=used,envelope=node['limit'],burn=used/node['limit'] if node['limit'] else None)
    scenario=dict(label='Director394illustration only;not measured readiness',scope=12,earned=1.5,
        fraction=.125,remaining=10.5,remaining_to_completed=7,baseline_cycles=baseline_cycles,
        same_productivity_remaining=7*baseline_cycles if baseline_cycles is not None else None,
        same_productivity_total=8*baseline_cycles if baseline_cycles is not None else None,
        total_envelope=total_envelope,required_improvement=None)
    if baseline_cycles is not None and total_envelope is not None:
        need(total_envelope>baseline_cycles,'ECONOMIC_ENVELOPE_NOT_ABOVE_SUNK')
        scenario['required_improvement']=7*baseline_cycles/(total_envelope-baseline_cycles)
    return dict(prospective_reserved_cycles=total,by_lane=counts,
        admin_share=counts['workflow_admin']/total if total else None,milestones=milestones,
        historical_baselines={k:t['baseline_slots'] for k,t in s['tasks'].items()},
        qualified_release=release_progress(s),scenario=scenario,
        limits='No uniform whole-project census or forecast; no finished-footage credit forR&D/admin.')


def reserve(con, state, root=None):
    p = guard(con, state, allow_existing=True,root=root)
    if p is None: return
    s = snapshot(con); t = s['tasks'][state['task']]
    key = state['task'] + ':' + str(state['cycle'])
    if key in s['cycles']: return
    need(state['cycle'] <= state['max_corrections'], 'ORIGINAL_ALLOWANCE_EXHAUSTED')
    append(con, 'cycle:' + key, 'cycle', dict(id=key, task=state['task'], node=t['node'],
        cycle=state['cycle'], features=p['active_features'], profile=t['profile'],
        **({'checkpoint_window':p['checkpoint']['window'],'checkpoint_method':p['checkpoint']['method']}
           if p.get('checkpoint_lane') else {}),
        lane=t.get('lane','production'),phase=state.get('planning_step') or state['stage']))


def finish_cycle(con, state, status, ident):
    s = snapshot(con); key = state['task'] + ':' + str(state['cycle'])
    if key not in s['cycles'] or s['cycles'][key]['completed']: return
    need(status in {'PASS', 'FAIL', 'UNKNOWN', 'TECHNICAL_FAILURE'}, 'CYCLE_RESULT')
    append(con, ident, 'cycle_result', dict(id=key, status=status))


def capture_outcomes(con,state,observations,ident):
    s=snapshot(con)
    if state['task'] not in s['tasks']:return
    mapping=state.get('brief',{}).get('production_contract397',{}).get('feature_map',{})
    failed={f for o in observations if o['status']=='FAIL' for f in mapping.get(o['requirement'],[])}
    for f in failed:
        append(con,ident+':'+f,'regression',dict(task=state['task'],feature=f,cycle=state['cycle']))


def scope_review(root, con, state, ident, data):
    from .production_contracts import scope_contract
    s = snapshot(con); p = task_progress(s, state['task'])
    need(data.get('task') == state['task'], 'SCOPE_TASK')
    need(data.get('decision') in {'split', 'keep', 'merge', 'change_method', 'retire'}, 'SCOPE_DECISION')
    scope_contract(root, data['diagnostic'])
    need(data['decision'] == data['diagnostic']['decision'], 'SCOPE_DECISION_CONTRADICTION')
    need(data.get('effect_counts') == {f: n + (s['reviews'].get(state['task'], {}).get('effect_counts', {}).get(f, 0))
                                     for f, n in p['ineffective_interventions'].items()}, 'SCOPE_COUNTS_NOT_CANONICAL')
    need(data.get('next_operation') == data['diagnostic']['first_operation'], 'SCOPE_NO_EXECUTABLE_CHANGE')
    need(isinstance(data.get('next_operation_binding'),dict) and
         data['next_operation_binding'].get('id') == data['next_operation'], 'SCOPE_OPERATION_BINDING')
    result=append(con, ident, 'scope_review', dict(data,reviewed_ages=p['feature_age'],proof_stamps=p['proof_stamps']))
    if data['decision']=='retire':
        t=s['tasks'][state['task']]
        result=append(con,ident+':retire','retire',dict(node=t['node'],reason=data['diagnostic']['failure_next'],authority=t['authority']))
    return result


def validate_plan(con, state, brief, root=None):
    s=snapshot(con)
    if state['task'] not in s['tasks']: return
    d=brief.get('production_contract397');need(d is not None,'STAGE_CONTRACT_REQUIRED')
    t=s['tasks'][state['task']]
    need(d['family']==t['node'] and d['capability'] in ancestors(s,t['node']), 'BRIEF_LINEAGE_CHANGED')
    need({f for fs in d['feature_map'].values() for f in fs}==set(t['features']), 'FEATURE_SCOPE_CHANGED')
    review=s['reviews'].get(state['task'])
    if review:
        need(review['next_operation_binding']==d['operations'][0], 'SCOPE_DECISION_NOT_APPLIED')
        need(review['diagnostic']==d['scope'], 'SCOPE_DIAGNOSIS_NOT_APPLIED')
    for p in d.get('input_proofs',[]):
        if p.get('diagnostic528'):
            from .standing_authority528 import diagnostic_input
            need(root is not None and p.get('consumer_steps'), 'DIAGNOSTIC_INPUT_ROOT_SCOPE')
            for step in p['consumer_steps']:
                need(step in {o['id'] for o in d['operations']}, 'INPUT_PROOF_CONSUMER_BINDING')
                diagnostic_input(root, brief, p, step, state)
            continue  # Deliberately unqualified input, restricted to same experiment.
        if p.get('director_acceptance519'):
            from . import director_acceptance519
            director_acceptance519.validate(root,p)
            need(set(p['consumer_steps']) <= {o['id'] for o in d['operations']},
                 'INPUT_PROOF_CONSUMER_BINDING')
            continue
        need(p.get('id') in s['proofs'], 'UNKNOWN_INPUT_PROOF')
        proof=s['proofs'][p['id']]
        need(proof['valid'] and proof['conditions']==p.get('conditions') and
             proof['conditions'].get('proof_kind')==p.get('kind'), 'INPUT_PROOF_STALE_OR_UNQUALIFIED')
        need(root is not None,'INPUT_PROOF_ROOT_REQUIRED')
        for b in proof['evidence'].values():rc.binding(root,b)
        need(p.get('artifact') in proof['evidence'].values(), 'INPUT_PROOF_ARTIFACT_NOT_QUALIFIED')
        need(p.get('consumer_steps') and set(p['consumer_steps']) <= {o['id'] for o in d['operations']},
             'INPUT_PROOF_CONSUMER_BINDING')


def capture_effect(con, state, ident, data):
    s = snapshot(con)
    if state['task'] not in s['tasks']: return
    contract = state.get('brief', {}).get('production_contract397', {})
    feature_map = contract.get('feature_map', {})
    for f in feature_map.get(data['key'], []):
        need(f in s['tasks'][state['task']]['features'], 'UNKNOWN_FEATURE')
        # Evaluation already verified against exact same-plan outcomes by retro.
        e = data['evaluation']
        row = con.execute('SELECT record FROM retrospective_events WHERE task=? AND event_id=?',
                          (state['task'], e['outcome_event'])).fetchone()
        need(row is not None, 'EFFECT_OUTCOME_REQUIRED')
        experiment = json.loads(row[0])['data']['attempt']
        append(con, ident + ':' + f, 'effect', dict(task=state['task'], feature=f,
               experiment=experiment, requirement=data['key'], result=e['result'], evidence=e['evidence']))


def retire(root, con, ident, data):
    rc.binding(root, data['authority'])
    s = snapshot(con)
    need(data.get('node') in s['nodes'] and isinstance(data.get('reason'), str) and data['reason'], 'RETIREMENT_SCOPE')
    return append(con, ident, 'retire', data)


def record_proof(root, con, state, ident, proof):
    """Only called after typed criterion/native review; not an arbitrary PASS API."""
    s = snapshot(con)
    need(state['task'] in s['tasks'], 'MIGRATION_REQUIRED')
    need(proof['feature'] in s['tasks'][state['task']]['features'], 'UNKNOWN_FEATURE')
    need(proof['task'] == state['task'] and proof['cycle'] == state['cycle'], 'PROOF_VERSION')
    need(proof.get('validated_contract') == pk.digest(state['brief']['production_contract397']), 'PROOF_CONTRACT')
    need(proof.get('evidence') and proof.get('conditions'), 'PROOF_EVIDENCE')
    for b in proof['evidence'].values(): rc.binding(root, b)
    from . import output_review485
    output_review485.guard_record_proof(root, con, state, proof)
    return append(con, ident, 'proof', proof)
