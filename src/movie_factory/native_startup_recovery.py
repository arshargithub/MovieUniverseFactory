"""Read-only proof of the narrow macOS Metal-before-Python startup failure.

Not a general worker retry, handler-error recovery or artistic correction.
"""
import json
from . import production_knowledge as pk,review_control as rc


def verify(root, run, step, handler_digest):
    def need(v):
        if not v:raise ValueError('NOT_VERIFIED_NATIVE_STARTUP_FAILURE')
    need(run.get('status')=='FAILED' and run.get('handler_digest')==handler_digest)
    out='.runtime/factory-native/'+run['id']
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
