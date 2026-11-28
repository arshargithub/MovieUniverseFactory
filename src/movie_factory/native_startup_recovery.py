"""Read-only proof of the narrow macOS Metal-before-Python startup failure.

Not a general worker retry, handler-error recovery or artistic correction.
"""
import json
from . import production_knowledge as pk,review_control as rc


def allowance_limit(root, state, bound, *, retry=False):
    """Explicit Director454 extension; never renew the default three implicitly.

    Same task/cycle/recipe set, immutable human source and at most two extra
    startup failures. This does not qualify a post-Python or artistic retry.
    """
    def need(v):
        if not v: raise ValueError('STARTUP_ALLOWANCE_SCOPE')
    rc.binding(root, bound)
    a = pk.read_json(root, bound['path'])
    need(a.get('decision') == 'approve_startup_recoveries')
    rc.binding(root, a['human_source']); rc.binding(root, a['failure'])
    need(a.get('task') == state['task'] and a.get('cycle') == state['cycle']
         and a.get('original_max_corrections') == state['max_corrections'])
    # Legacy454 retains its exact3+2 envelope. Explicit473may start at the
    # actual retained count, with its own fixed recipe-bound grant. Neither
    # path renews automatically or applies to a later artistic cycle.
    origin = a.get('starting_count')
    if a.get('version', 1) == 2:
        need(type(origin) is int and origin >= 3 and
             type(a.get('additional_recoveries')) is int and
             1 <= a['additional_recoveries'] <= 3 and
             a.get('maximum_count') == origin + a['additional_recoveries'])
    else:
        need(origin == 3 and type(a.get('additional_recoveries')) is int
             and 1 <= a['additional_recoveries'] <= 2
             and a.get('maximum_count') == 3 + a['additional_recoveries'])
    count = state.get('technical_recoveries', 0)
    need(origin <= count < a['maximum_count'] if retry else origin < count <= a['maximum_count'])
    strategy = state['planning_artifacts'].get('STRATEGIZING')
    if strategy is not None:
        recipes = [x['native_recipe'] for x in strategy['steps']]
    else:
        need(not retry and bool(state.get('recovery_history')))
        recipes = state['recovery_history'][-1]['recipes']
    need(sorted(x['sha256'] for x in recipes) == sorted(a['recipe_sha256s']))
    failure = pk.read_json(root, a['failure']['path'])
    need(failure.get('run_id') == a.get('failed_run')
         and failure.get('cycle') == state['cycle']
         and failure.get('status') == 'VERIFIED_BEFORE_PYTHON_SCENE_LOAD')
    if count > origin:
        prior = state['recovery_history'][-1]
        need(prior.get('startup_allowance') == bound and prior.get('verified_startup_failure') is True)
    return a['maximum_count']


def verify(root, run, step, handler_digest):
    def need(v):
        if not v:raise ValueError('NOT_VERIFIED_NATIVE_STARTUP_FAILURE')
    need(run.get('status')=='FAILED' and run.get('handler_digest')==handler_digest)
    out='.runtime/factory-native/'+run['id']
    # Disk Arbitration may be denied to a sandboxed caller before the runner
    # even creates its output directory. Verify the exact preflight, original
    # canonical job, unchanged recipe and the live volume before retrying.
    from . import storage545
    disk_error = "CalledProcessError: Command '['/usr/sbin/diskutil', 'info', '-plist', '/Volumes/MovieFactorySSD']' returned non-zero exit status 1."
    if run.get('error') == disk_error:
        from pathlib import Path
        from re import fullmatch
        need(root == storage545.ROOT and fullmatch(r'[a-zA-Z0-9_-]{1,96}',run['id']))
        dest = root / out
        need(not dest.exists() and not dest.is_symlink() and run['step'] == step['id'])
        rc.binding(root,run['parent'])
        rc.binding(root,step['native_recipe'])
        recipe=pk.read_json(root,step['native_recipe']['path'])
        job=dict(mode='nihang_patch' if recipe['operation']=='nihang_patch' else 'nihang_control',
                 parent_native=str(rc.path(root,run['parent']['path'])), output_dir=str(dest),seed=332,
                 profile=dict(name='inspect332',width=64,height=64,samples=1,device='CPU',shots=[]),
                 recipe=recipe,repository_root=str(root))
        need(pk.digest(job)==run['job_digest'])
        live=storage545.guard(root)
        return dict(prelaunch='diskutil_info_failed_before_output_creation',volume_uuid=live['volume_uuid'],
                    job_digest=run['job_digest'],parent=run['parent'],recipe=step['native_recipe'])
    names={'runner':out+'/runner-status.json','job':out+'/job.json','stdout':out+'/stdout.log',
           'crash':out+'/.worker_runtime/temp/blender.crash.txt'}
    paths={k:rc.path(root,v) for k,v in names.items()}
    need(all(p.is_file() and not p.is_symlink() for p in paths.values()))
    need(not any(rc.path(root,out+'/'+n).exists() for n in ('worker-status.json','snapshot.json','scene.blend','patch-evidence.json','frame.png')))
    status=json.loads(paths['runner'].read_text());job=json.loads(paths['job'].read_text())
    need(status.get('exit_code')==-11 and status.get('error')=='Worker did not produce status')
    need(pk.digest(job)==run['job_digest'] and job.get('recipe')==pk.read_json(root,step['native_recipe']['path']))
    need(job.get('parent_native')==str(rc.path(root,run['parent']['path'])))
    text=paths['crash'].read_text();stdout=paths['stdout'].read_text()
    need('metal_is_supported' in text and 'WM_init' in text and '# Python backtrace' in text)
    need(not text.split('# Python backtrace',1)[1].strip() and 'Read blend' not in stdout)
    return {k:dict(path=v,sha256=pk.file_hash(paths[k])) for k,v in names.items()}
