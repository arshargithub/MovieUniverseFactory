"""Narrow native dispatch bridge with registered source-preserving controls.

Durable pre-dispatch reservation, source/plan/dependency admission, immutable
output bindings, explicit internal step review. No shell/code-string interface.
An in-process capability is accidental-bypass protection, not an OS sandbox.
"""
from contextlib import closing
from pathlib import Path
import json
import math
import re
from . import production_knowledge as pk
from . import review_control as rc
from . import retrospective as retro
from .production_workflow import require, nonempty, rows, bindings

_ACTIVE = {}
BLENDER_BIN = '/Applications/Blender.app/Contents/MacOS/Blender'


def timeout_limit(recipe, *, task=None, unit=None):
    """370 cache and task-scoped463 review renders; all other calls keep600s."""
    if (isinstance(recipe, dict) and recipe.get('operation') == 'nihang_patch'
            and recipe.get('edits') == [dict(kind='mounted_padcontact369',
                                            target='fitted saddle blanket292', mode='envelope')]):
        return 1200
    if (task == 'sikh335-supporting-appearance'
            and unit in {'plant463','rein463','hoist463','transfer463','flag463','finish463'}
            and isinstance(recipe, dict) and recipe.get('operation') == 'nihang_frames'
            and recipe.get('view') in {'leader_left_chain434','leader_left_chain434_reverse',
                'rein441_R_chain','rein441_R_reverse_chain','leader_fullrear455',
                'flag363','flag363_reverse','shot425_leader'}
            and recipe.get('width') == 432 and recipe.get('height') in {432,768}
            and recipe.get('samples') == 4 and isinstance(recipe.get('frames'),list)
            and 1 <= len(recipe['frames']) <= 16):
        return 1200  # Local fixed-profile review frames; no grant/retry/spend change.
    return 600


def engine_digest():
    folder = Path(__file__).parent / 'adapters/blender'
    files={str(p.relative_to(folder)): pk.file_hash(p) for p in sorted(folder.glob('*.py'))}
    files['shared/failure_recovery438.py']=pk.file_hash(Path(__file__).with_name('failure_recovery438.py'))
    files['shared/output_review485.py']=pk.file_hash(Path(__file__).with_name('output_review485.py'))
    return pk.digest(files)


def evidence517_outputs(recipe):
    """Fixed worker-owned evidence names; no caller-supplied artifact paths."""
    if recipe.get('operation')!='nihang_evidence517':return {}
    return dict(frames='frames.json',ownership517='evidence517.json',dense517='readback517.npz')


def check_capability(capability, job):
    entry = _ACTIVE.get(id(capability))
    require(entry is not None and entry['capability'] is capability, 'ROUTE_FIRST_NATIVE_ADMISSION_REQUIRED')
    require(not entry['used'] and entry['digest'] == pk.digest(job), 'NATIVE_CAPABILITY_REPLAY_OR_SUBSTITUTION')
    entry['controller']._fresh(entry['state'])
    current = entry['controller'].state(entry['state']['task'])
    from .failure_recovery438 import validate_policy
    validate_policy(entry['controller'].root,current['brief'])
    with closing(entry['controller'].connect()) as con:
        from . import production_governance as gov
        gov.guard(con,current,allow_existing=True,root=entry['controller'].root)
        retro.guard(con,current)
        retro.check_proofs(entry['controller'].root,con,current)
        require(retro.snapshot(con,current['task'])['sequence']==entry['retro_sequence'], 'RETRO_ADMISSION_CHANGED')
    require(current['stage'] == 'EXECUTING' and all(current[k] == entry['state'][k]
            for k in ('cycle', 'fingerprint')), 'NATIVE_ADMISSION_CHANGED')
    require(entry['engine'] == engine_digest(), 'NATIVE_HANDLER_CHANGED')
    entry['used'] = True


class Bridge:
    def __init__(self, controller):
        self.c = controller
        from .failure_recovery438 import install
        with closing(controller.connect()) as con:
            install(con)
        with closing(controller.connect()) as con:
            con.executescript('''
                CREATE TABLE IF NOT EXISTS native_runs (
                    id TEXT PRIMARY KEY, task TEXT NOT NULL, cycle INTEGER NOT NULL,
                    fingerprint TEXT NOT NULL, step TEXT NOT NULL, record TEXT NOT NULL,
                    UNIQUE(task, cycle, fingerprint, step));
                CREATE TABLE IF NOT EXISTS native_reviews (
                    run TEXT PRIMARY KEY, record TEXT NOT NULL);
                CREATE TRIGGER IF NOT EXISTS native_runs_closed BEFORE UPDATE ON native_runs
                    WHEN json_extract(OLD.record, '$.status') != 'RESERVED'
                    BEGIN SELECT RAISE(ABORT, 'closed native run'); END;
                CREATE TRIGGER IF NOT EXISTS native_runs_no_delete BEFORE DELETE ON native_runs
                    BEGIN SELECT RAISE(ABORT, 'immutable native run'); END;
                CREATE TRIGGER IF NOT EXISTS native_reviews_no_update BEFORE UPDATE ON native_reviews
                    BEGIN SELECT RAISE(ABORT, 'immutable native review'); END;
                CREATE TRIGGER IF NOT EXISTS native_reviews_no_delete BEFORE DELETE ON native_reviews
                    BEGIN SELECT RAISE(ABORT, 'immutable native review'); END;
            ''')

    def runs(self, state):
        with closing(self.c.connect()) as con:
            if 'fingerprint' not in state:
                require(state.get('stage') == 'BRIEFING' and not con.execute(
                    'SELECT 1 FROM native_runs WHERE task=? AND cycle=?',
                    (state['task'], state['cycle'])).fetchone(), 'NATIVE_STATE_BINDING_MISSING')
                return {}  # Unadmitted planning draft has no current native run.
            return {r['step']: json.loads(r['record']) for r in con.execute(
                'SELECT step,record FROM native_runs WHERE task=? AND cycle=? AND fingerprint=?',
                (state['task'], state['cycle'], state['fingerprint']))}

    def review(self, run):
        with closing(self.c.connect()) as con:
            row = con.execute('SELECT record FROM native_reviews WHERE run=?', (run,)).fetchone()
        require(row is not None, 'STEP_REVIEW_NOT_RUN')
        return json.loads(row[0])

    @pk.hash_checked
    def qualified(self, run, *, revealing_only=False):
        require(run['status'] == 'RETURNED', 'NATIVE_JOB_NOT_SUCCESSFUL')
        require(run['handler_digest'] == engine_digest(), 'NATIVE_HANDLER_CHANGED')
        bindings(self.c.root, run['artifacts'])
        self.check_dependencies(run)
        verdict = self.review(run['id'])
        require(verdict['verdict'] == 'PASS' and not verdict['open_defects'], 'DEPENDENCY_REVIEW_FAILED')
        require(verdict['run_digest'] == pk.digest(run), 'STEP_REVIEW_STALE')
        bindings(self.c.root, verdict['evidence'])
        if not revealing_only and any(s.get('proof_kind') in {'target_form','pose_form','continuous','finish'}
                                      for s in verdict.get('subproofs397', [])):
            from . import output_review485
            with closing(self.c.connect()) as con:
                if output_review485.policy(self.c.root, con):
                    output_review485._receipt(self.c.root, con, verdict.get('output_review485'))

    def check_dependencies(self, run):
        for dependency in run.get('dependencies', {}).values():
            rc.binding(self.c.root, dependency)

    def reviewed_pose_input455(self, state, step, parent):
        """Read-only render reuse only: valid same-task canonical pose + native review.

        Dispatch still validates routing, all source bindings, retirement, budgets,
        operation contracts and the actual worker. No authoring exception.
        """
        from . import production_governance as gov
        with closing(self.c.connect()) as con:
            canonical=gov.snapshot(con)
            inputs=state['brief'].get('production_contract397',{}).get('input_proofs',[])
            matches=[]
            for item in inputs:
                if item.get('kind')!='pose_form' or item.get('artifact')!=parent or step not in item.get('consumer_steps',[]):continue
                proof=canonical.get('proofs',{}).get(item.get('id'),{})
                if proof.get('task')!=state['task'] or not proof.get('valid') or proof.get('conditions')!=item.get('conditions') or proof.get('conditions',{}).get('proof_kind')!='pose_form' or proof.get('conditions',{}).get('native')!=parent:continue
                if parent not in proof.get('evidence',{}).values():continue
                matches.append(item)
            if len(matches)!=1:return False
            records=[json.loads(row[0]) for row in con.execute('SELECT record FROM native_runs WHERE task=? AND cycle<?',(state['task'],state['cycle']))]
        sources=[r for r in records if r.get('artifacts',{}).get('native')==parent]
        if len(sources)!=1:return False
        self.qualified(sources[0])
        return sources[0]

    @pk.hash_checked
    def dispatch(self, task, step, run_id, *, parent, blender_bin, timeout=300, recipe=None):
        """Registered inspection or bound no-edit persistence/render control."""
        from .task_router import DATABASE
        from .adapters.blender.runner import run_blender
        require(blender_bin == BLENDER_BIN, 'UNREGISTERED_NATIVE_EXECUTABLE')
        require(type(timeout) in {int, float} and 0 < timeout <= 1200, 'NATIVE_TIMEOUT_BOUND')
        if recipe is None:
            require(timeout <= 600, 'NATIVE_TIMEOUT_BOUND')
        require(self.c.database == self.c.root / DATABASE, 'NATIVE_CANONICAL_CONTROLLER_REQUIRED')
        state = self.c.state(task)
        self.c._fresh(state)
        require(state['mode'] == 'local_native', 'OFFLINE_OR_FROZEN_CANNOT_LAUNCH_NATIVE')
        require(state['stage'] == 'EXECUTING', 'NATIVE_BEFORE_PLANNING_ADMISSION')
        require('native_inspect' in state['routing']['request']['operations'], 'UNROUTED_NATIVE_OPERATION')
        steps = rows(state['planning_artifacts']['STRATEGIZING']['steps'])
        require(step in steps, 'UNPLANNED_NATIVE_STEP')
        recipe_data = None
        if recipe is not None:
            from .adapters.blender.nihang_control import validate
            require(steps[step].get('native_recipe') == recipe, 'UNPLANNED_NATIVE_RECIPE')
            require(recipe in state['brief']['source_bindings'].values(), 'UNBOUND_NATIVE_RECIPE')
            rc.binding(self.c.root, recipe)
            raw_recipe = pk.read_json(self.c.root, recipe['path'])
            if raw_recipe.get('operation') == 'nihang_patch':
                from .adapters.blender.nihang_patch import validate
                require('edit' in state['routing']['request']['operations'], 'UNROUTED_NATIVE_EDIT')
            recipe_data = validate(raw_recipe)
            if recipe_data['operation'] in {'nihang_render','nihang_frames','nihang_evidence517'}:
                require('render' in state['routing']['request']['operations'], 'UNROUTED_RENDER')
        else:
            require(not steps[step].get('native_recipe'), 'NATIVE_RECIPE_REQUIRED')
        require(timeout <= timeout_limit(recipe_data, task=task, unit=state.get('brief',{}).get('work_unit',{}).get('id')), 'NATIVE_TIMEOUT_BOUND')
        previous = self.runs(state)
        from . import production_governance as gov
        with closing(self.c.connect()) as con:
            progress = gov.guard(con,state,allow_existing=True,recipe_digest=pk.digest(recipe_data) if recipe_data else None,root=self.c.root,recipe_binding=recipe)
            if progress and progress.get('checkpoint_lane'):
                gov.checkpoints.native_parent(self.c.root,con,state,parent,recipe)
            gov.validate_plan(con,state,state['brief'],self.c.root)
            from . import output_review485
            from . import ordered_units555
            ordered_units555.before_edit(self.c.root, con, state, recipe_data, parent)
            output_review485.require_art_inputs(self.c.root, con, state['brief'], step)
            evidence485 = output_review485.preflight_render(self.c.root, con, state, step, recipe_data or {})
        from . import production_contracts as pc
        op = next(x for x in state['brief']['production_contract397']['operations'] if x['id']==step)
        revealing_only = (recipe_data and recipe_data['operation'] in {'nihang_render','nihang_frames','nihang_evidence517'}
                          and op['class']=='control' and set(op['requires']) <= {'transport'})
        prior_reviews = {}
        for dep in steps[step]['depends_on']:
            if dep in previous:
                prior_reviews[dep] = self.review(previous[dep]['id'])
        pc.native_operation(self.c.root, state, step, recipe_data, previous, prior_reviews, parent=parent)
        from .failure_recovery438 import native_admission
        with closing(self.c.connect()) as con:
            native_admission(self.c.root,con,state,step,recipe_data or {})
        from . import work_units
        work_units.native(state, recipe_data)
        require(step not in previous, 'NATIVE_STEP_ALREADY_ATTEMPTED_REPLAN_REQUIRED')
        for dep in steps[step]['depends_on']:
            require(dep in previous, 'DEPENDENCY_NOT_RUN')
            self.qualified(previous[dep], revealing_only=revealing_only)
        rc.binding(self.c.root, parent)
        admitted = list(state['brief']['source_bindings'].values())
        for run in previous.values():
            admitted.extend(run.get('artifacts', {}).values())
        require(parent in admitted, 'UNBOUND_NATIVE_INPUT')
        require(Path(parent['path']).suffix == '.blend', 'INSPECT_REQUIRES_NATIVE')
        render_source_run=None
        if recipe_data and recipe_data['operation'] in {'nihang_render','nihang_frames','nihang_evidence517'}:
            render_source_run=next((previous[d] for d in steps[step]['depends_on']
                                   if previous[d].get('artifacts',{}).get('native')==parent),None)
            if render_source_run is None:render_source_run=self.reviewed_pose_input455(state,step,parent)
            require(bool(render_source_run),'RENDER_REQUIRES_REVIEWED_NATIVE')
        require(re.fullmatch(r'[a-zA-Z0-9_-]{1,96}', run_id) is not None, 'NATIVE_RUN_ID')
        output = rc.path(self.c.root, '.runtime/factory-native/' + run_id)
        require(not output.exists(), 'NATIVE_OUTPUT_EXISTS')
        job = {'mode': 'inspect', 'parent_native': str(rc.path(self.c.root, parent['path'])),
               'output_dir': str(output), 'seed': 332,
               'profile': {'name': 'inspect332', 'width': 64, 'height': 64,
                           'samples': 1, 'device': 'CPU', 'shots': []}}
        if recipe_data:
            job.update(mode='nihang_control', recipe=recipe_data, repository_root=str(self.c.root))
            if recipe_data['operation'] == 'nihang_patch': job['mode'] = 'nihang_patch'
        record = {'id': run_id, 'task': task, 'step': step, 'cycle': state['cycle'],
                  'fingerprint': state['fingerprint'], 'parent': parent,
                  'job_digest': pk.digest(job), 'handler_digest': engine_digest(), 'status': 'RESERVED',
                  'timeout_seconds': timeout}
        # Reservation precedes any process or output directory. Crash between
        # these writes leaves a held lease, never an automatic retry permission.
        self.c.job(task, run_id, 'acquire', 'native-acquire:' + run_id)
        current = self.c.state(task)
        if any(current[k] != state[k] for k in ('cycle', 'fingerprint')):
            self.c.job(task, run_id, 'release', 'native-release:' + run_id)
            require(False, 'NATIVE_ADMISSION_CHANGED')
        with self.c.transaction() as con:
            current = self.c._state(con,task)
            if gov.checkpoints.eligible(gov.snapshot(con),task):
                progress = gov.guard(con,current,allow_existing=True,recipe_digest=pk.digest(recipe_data) if recipe_data else None,
                          root=self.c.root,recipe_binding=recipe)
                if progress.get('checkpoint_lane'):
                    gov.checkpoints.native_parent(self.c.root,con,current,parent,recipe)
            native_admission(self.c.root,con,current,step,recipe_data or {},record_id=run_id)
            retro.guard(con,current)
            retro.check_proofs(self.c.root,con,current)
            retro_sequence = retro.snapshot(con,task)['sequence']
            con.execute('INSERT INTO native_runs VALUES(?,?,?,?,?,?)',
                        (run_id, task, state['cycle'], state['fingerprint'], step, json.dumps(record)))
        capability = object()
        _ACTIVE[id(capability)] = {'capability': capability, 'used': False, 'digest': pk.digest(job),
                                  'controller': self.c, 'state': state, 'engine': record['handler_digest'], 'retro_sequence':retro_sequence}
        try:
            # Native execution is a trust boundary: reread input bytes afterward.
            pk.clear_hash_scope()
            try:
                result = run_blender(job, blender_bin=blender_bin, timeout=timeout, _admission=capability)
            finally:
                pk.clear_hash_scope()
            require(result.get('ok') is True, 'NATIVE_WORKER_FAILED')
            require(engine_digest() == record['handler_digest'], 'NATIVE_HANDLER_CHANGED')
            self.c._fresh(state)
            rc.binding(self.c.root, parent)
            snapshot = output / 'snapshot.json'
            require(snapshot.is_file() and not snapshot.is_symlink(), 'NATIVE_OUTPUT_MISSING')
            # Parse before accepting it as structural evidence; content judgment
            # belongs to the separate step and final review, not successful exit.
            require(isinstance(json.loads(snapshot.read_text()), dict), 'NATIVE_OUTPUT_INVALID')
            record.update(status='RETURNED', artifacts={'snapshot': {
                'path': str(snapshot.relative_to(self.c.root)), 'sha256': pk.file_hash(snapshot)}})
            if recipe_data:
                names = {'dependencies': 'dependencies.json', 'scripts': 'script-diagnostics.json'}
                names.update({'native': 'scene.blend'} if recipe_data['operation'] in {'nihang_save', 'nihang_patch'}
                             else {'frame': 'frame.png'})
                if recipe_data['operation'] == 'nihang_rig_inspect':
                    names.pop('frame')
                    names['rig'] = 'rig.json'
                if recipe_data['operation']=='nihang_cast_inspect':
                    names.pop('frame')
                    names['cast']='cast.json'
                if recipe_data['operation'] == 'nihang_patch': names['patch'] = 'patch-evidence.json'
                if recipe_data['operation'] == 'nihang_frames':names['frames']='frames.json'
                names.update(evidence517_outputs(recipe_data))
                for name, filename in names.items():
                    artifact = output / filename
                    require(artifact.is_file() and not artifact.is_symlink() and artifact.stat().st_size > 0,
                            'NATIVE_OUTPUT_MISSING:' + name)
                    record['artifacts'][name] = {'path': str(artifact.relative_to(self.c.root)),
                                                 'sha256': pk.file_hash(artifact)}
                deps = json.loads((output / 'dependencies.json').read_text())
                require(isinstance(deps.get('bindings'), dict), 'NATIVE_DEPENDENCY_INVENTORY')
                record['dependencies'] = deps['bindings']
                self.check_dependencies(record)
                record['recipe'] = recipe
                if recipe_data['operation'] in {'nihang_render','nihang_frames','nihang_evidence517'}:
                    from PIL import Image
                    with Image.open(output / 'frame.png') as im:
                        im.load()
                        require(im.format == 'PNG' and im.size == (recipe_data['width'], recipe_data['height']),
                                'NATIVE_IMAGE_PROFILE')
                    if recipe_data['operation']=='nihang_frames':
                        manifest=json.loads((output/'frames.json').read_text())
                        require(isinstance(manifest,list) and [r.get('frame') for r in manifest]==recipe_data['frames'],
                                'NATIVE_FRAME_MANIFEST')
                        for row in manifest:
                            if 'view' in recipe_data:
                                require(row.get('view')==recipe_data['view'], 'NATIVE_DIAGNOSTIC_VIEW')
                                matrix=row.get('camera_matrix')
                                require(isinstance(matrix,list) and len(matrix)==4 and
                                        all(isinstance(r,list) and len(r)==4 and
                                            all(type(v) in (int,float) and math.isfinite(v) for v in r)
                                            for r in matrix), 'NATIVE_DIAGNOSTIC_CAMERA')
                            expected='frame.png' if row['frame']==recipe_data['frame'] else f"frame-{row['frame']:04d}.png"
                            require(row.get('file')==expected,'NATIVE_FRAME_NAME')
                            image=output/expected
                            require(image.is_file() and not image.is_symlink() and pk.file_hash(image)==row.get('sha256'),
                                    'NATIVE_FRAME_HASH')
                            with Image.open(image) as im:
                                im.load()
                                require(im.format=='PNG' and im.size==(recipe_data['width'],recipe_data['height']),
                                        'NATIVE_IMAGE_PROFILE')
                            record['artifacts']['frame_'+str(row['frame'])]={'path':str(image.relative_to(self.c.root)),
                                                                          'sha256':row['sha256']}
                    source_run=render_source_run
                    require(bool(source_run),'RENDER_REQUIRES_REVIEWED_NATIVE')
                    self.qualified(source_run, revealing_only=revealing_only)
                    before = pk.read_json(self.c.root, source_run['artifacts']['snapshot']['path'])
                    after = json.loads(snapshot.read_text())
                    require(before == after, 'NATIVE_SELECTED_STATE_DRIFT')
                    require(source_run.get('dependencies') == record['dependencies'], 'NATIVE_DEPENDENCY_DRIFT')
        except Exception as e:
            record.update(status='FAILED', error=type(e).__name__ + ': ' + str(e))
        finally:
            _ACTIVE.pop(id(capability), None)
        # BaseException/process death intentionally retains RESERVED and lease.
        # Operator must establish process termination before recovery; no replay.
        with self.c.transaction() as con:
            if record['status'] == 'RETURNED' and evidence485 is not None:
                subjects = [parent]; current = parent; seen = set()
                historical = [json.loads(r[0]) for r in con.execute(
                    'SELECT record FROM native_runs WHERE task=?', (task,))]
                while current['path'] not in seen:
                    seen.add(current['path'])
                    matches = [r for r in historical if r.get('status') == 'RETURNED'
                               and r.get('artifacts', {}).get('native') == current]
                    if len(matches) != 1 or not matches[0].get('recipe'):
                        break
                    previous_recipe = pk.read_json(self.c.root, matches[0]['recipe']['path'])
                    if previous_recipe.get('operation') != 'nihang_save':
                        break  # Authored variants are not aliases of a retained master.
                    current = matches[0]['parent']; subjects.append(current)
                output_review485.expose(self.c.root, con, state, subjects, evidence485['criteria'],
                    {k:v for k,v in record['artifacts'].items() if k=='frame' or k.startswith('frame_')},
                    'revealing485:' + run_id)
            con.execute('UPDATE native_runs SET record=? WHERE id=?', (json.dumps(record), run_id))
            retro.auto_outcome(con,state,'worker:'+run_id,
                [dict(requirement='__worker__',status='PASS' if record['status']=='RETURNED' else 'FAIL',
                      observation=record.get('error','Worker returned; not appearance qualification.'))],
                origin='worker',evidence=record.get('artifacts',{}))
            if record['status'] != 'RETURNED':
                from . import production_governance as gov
                gov.finish_cycle(con,state,'TECHNICAL_FAILURE','worker-cycle:' + run_id)
        self.c.job(task, run_id, 'release', 'native-release:' + run_id)
        return record

    @pk.hash_checked
    def record_review(self, task, step, verdict):
        state = self.c.state(task)
        self.c._fresh(state)
        require(state['stage'] == 'EXECUTING', 'NATIVE_REVIEW_OUTSIDE_EXECUTION')
        run = self.runs(state)[step]
        require(run['status'] == 'RETURNED', 'NATIVE_JOB_NOT_SUCCESSFUL')
        require(run['handler_digest'] == engine_digest(), 'NATIVE_HANDLER_CHANGED')
        require(verdict.get('verdict') in {'PASS', 'FAIL', 'NOT_RUN'}, 'NATIVE_REVIEW_VERDICT')
        if 'frame' in run['artifacts'] and 'scripts' in run['artifacts']:
            diagnostics = pk.read_json(self.c.root, run['artifacts']['scripts']['path'])
            require(not diagnostics.get('known_source_defects') or verdict['verdict'] != 'PASS',
                    'KNOWN_NATIVE_DEFECT_CANNOT_PASS_VISUAL_REVIEW')
        for key in ('observation', 'comparison'):
            require(nonempty(verdict.get(key)), 'NATIVE_REVIEW_OBSERVATION_REQUIRED')
        require(isinstance(verdict.get('open_defects'), list), 'NATIVE_DEFECTS_REQUIRED')
        from . import work_units
        work_units.component_disposition(state['brief'].get('work_unit'), verdict)
        require(verdict['run_digest'] == pk.digest(run), 'STEP_REVIEW_STALE')
        bindings(self.c.root, run['artifacts'])
        bindings(self.c.root, verdict['evidence'])
        from . import production_contracts as pc
        pc.native_review(state, step, run, verdict)
        require(all(b in verdict['evidence'].values() for b in run['artifacts'].values()), 'REVIEW_MUST_INSPECT_ACTUAL_OUTPUT')
        proof_artifacts = run['artifacts']
        if subproof_uses_dependencies(run, verdict.get('subproofs397', [])):
            previous=self.runs(state)
            proof_artifacts=subproof_artifacts(state,step,run,previous)
            for dep in rows(state['planning_artifacts']['STRATEGIZING']['steps'])[step]['depends_on']:
                self.qualified(previous[dep])
        with self.c.transaction() as con:
            from . import output_review485
            if verdict['verdict'] == 'PASS':
                for sub in verdict.get('subproofs397', []):
                    if sub.get('proof_kind') in output_review485.ART:
                        output_review485.validate_promotion(self.c.root, con, state,
                            {'version':run['id'], 'artifacts':proof_artifacts},
                            dict(sub, output_review485=verdict.get('output_review485')), set(sub['criteria']))
            old = con.execute('SELECT record FROM native_reviews WHERE run=?',(run['id'],)).fetchone()
            if old:
                require(json.loads(old[0])==verdict,'RETRO_EVENT_CONFLICT')
                return verdict
            con.execute('INSERT INTO native_reviews VALUES(?,?)', (run['id'], json.dumps(verdict)))
            requirements = rows(state['planning_artifacts']['STRATEGIZING']['steps'])[step]['requirements']
            status = 'FAIL' if verdict['open_defects'] else ('UNKNOWN' if verdict['verdict']=='NOT_RUN' else verdict['verdict'])
            outcomes = review_observations(requirements, state['brief']['requirements'], verdict, status)
            retro.auto_outcome(con,state,'native-review:'+run['id'],
                outcomes,
                origin='native_review',evidence=verdict['evidence'],extra=verdict.get('retrospective_observations'))
            from . import production_governance as gov
            if status == 'FAIL': gov.finish_cycle(con,state,'FAIL','native-cycle:' + run['id'])
            if verdict.get('cycle_disposition',{}).get('category')=='art_rejected':
                gov.capture_outcomes(con,state,outcomes,'native-feature:'+run['id'])
            for index, sub in enumerate(verdict.get('subproofs397', [])):
                require(verdict['verdict']=='PASS' and not verdict['open_defects'], 'FAILED_SUBPROOF397')
                candidate = {'version':run['id'],'artifacts':proof_artifacts}
                require(all(e['binding'] in proof_artifacts.values() for e in sub['evidence'].values()),
                        'SUBPROOF_NOT_NATIVE_OUTPUT397')
                bad, missing, features = pc.review(self.c.root,state['brief'],candidate,sub,subset=sub['criteria'])
                require(not bad and not missing and sub['feature'] in features, 'SUBPROOF_NOT_QUALIFIED397')
                observed={x['requirement']:x['status'] for x in outcomes}
                require(all(observed.get(r)=='PASS' for r in sub['criteria']), 'SUBPROOF_CONTRADICTS_NATIVE_REVIEW397')
                require(sub.get('proof_kind') in verdict.get('proof_kinds397',[]), 'SUBPROOF_KIND397')
                child_conditions = pc.child_proof(state['brief']['production_contract397'],
                                                  sub['criteria'], sub['proof_kind'],state['brief']['references'])
                from .outcome_review463 import proof_conditions
                outcome_conditions = proof_conditions(state['brief'], sub['criteria'], sub)
                gov.record_proof(self.c.root,con,state,'subproof:'+run['id']+':'+str(index),
                    dict(id=run['id']+':'+str(index),task=task,cycle=state['cycle'],feature=sub['feature'],
                         validated_contract=pk.digest(state['brief']['production_contract397']),
                         conditions=dict(sub['conditions'],proof_kind=sub['proof_kind'],
                                         output_review485=verdict.get('output_review485'),
                                         criteria485=sub['criteria'], candidate_digest485=pk.digest(candidate),
                                         **child_conditions, **outcome_conditions),
                         evidence={**proof_artifacts,'source_native':run['parent'],
                                   **{k:e['binding'] for k,e in sub['evidence'].items()}}))
        return verdict


def subproof_uses_dependencies(run, subproofs):
    """Keep legacy single-output candidate identity unless other views are cited.

    External bindings still must pass the explicit same-candidate dependency
    checks below; this predicate grants no extra evidence authority.
    """
    own = list(run['artifacts'].values())
    return any(e['binding'] not in own for sub in subproofs
               for e in sub['evidence'].values())


def subproof_artifacts(state, step, run, previous):
    """Only explicit same-candidate dependencies may supply multi-view proof."""
    steps=rows(state['planning_artifacts']['STRATEGIZING']['steps'])
    evidence=dict(run['artifacts'])
    for dep in steps[step]['depends_on']:
        require(dep in previous, 'SUBPROOF_DEPENDENCY_MISSING397')
        other=previous[dep]
        require(all(other.get(k)==run.get(k) for k in ('task','cycle','fingerprint')),
                'SUBPROOF_DEPENDENCY_LINEAGE397')
        require(other.get('status')=='RETURNED', 'SUBPROOF_DEPENDENCY_FAILED397')
        same=(other['artifacts']['native']==run['parent'] if 'native' in other.get('artifacts',{}) else other.get('parent')==run['parent'])
        require(same, 'SUBPROOF_DIFFERENT_CANDIDATE397')
        evidence.update({dep+':'+k:v for k,v in other['artifacts'].items()})
    return evidence


def review_observations(requirements, brief_requirements, verdict, status):
    """Step availability is not whole-art or human AV acceptance.

    Explicit component observations may retain NOT_TESTED; they cannot erase
    open native defects or promote an unavailable/failed native step.
    """
    override=verdict.get('requirement_outcomes')
    if override is not None:
        require(isinstance(override,dict) and set(override)==set(requirements),'NATIVE_OUTCOME_COVERAGE')
    reqs=rows(brief_requirements);result=[]
    for rid in requirements:
        item=override[rid] if override is not None else dict(status=status,observation=verdict['observation'])
        require(item.get('status') in {'PASS','FAIL','UNKNOWN','NOT_TESTED'} and nonempty(item.get('observation')),'NATIVE_OUTCOME_VERDICT')
        if reqs[rid]['director_av']:
            require(override is None or item['status']!='PASS','NATIVE_AV_CANNOT_BE_SELF_PASSED')
            item=dict(status='FAIL' if item['status']=='FAIL' else 'NOT_TESTED',observation='Human audiovisual judgment remains pending; native failure, if any, remains a failure. '+item['observation'])
        if status=='FAIL':require(item['status']=='FAIL','NATIVE_OUTCOME_HIDES_FAILURE')
        if item['status']=='PASS':require(verdict['verdict']=='PASS','NATIVE_OUTCOME_PROMOTES_FAILURE')
        result.append(dict(requirement=rid,**item))
    return result


def validate_candidate(controller, state, result):
    bridge = Bridge(controller)
    steps = rows(state['planning_artifacts']['STRATEGIZING']['steps'])
    runs = bridge.runs(state)
    require(set(runs) == set(steps), 'NATIVE_STEPS_INCOMPLETE')
    expected = {}
    for step, run in runs.items():
        bridge.qualified(run)
        expected.update({step + ':' + name: binding for name, binding in run['artifacts'].items()})
    require(result['candidate']['artifacts'] == expected, 'NATIVE_CANDIDATE_NOT_DISPATCH_OUTPUTS')
