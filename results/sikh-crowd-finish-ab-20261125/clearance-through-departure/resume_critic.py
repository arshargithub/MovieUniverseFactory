"""One recovery of the unchanged eight-image assignment after runtime initialization ended."""
import tempfile
from pathlib import Path
from contextlib import closing
from movie_factory import output_review485 as eyes,production_workflow as wf
from movie_factory.hash_validation479 import scope
from conform import bind,read,write,D

def run():
    ctl=wf.Controller(Path.cwd(),'.runtime/factory-entry.sqlite3');d=D/'independent'
    original='clearance-context110-continuity-critic'; new=original+'-startup-retry'
    req=read(d/'request.json')['request']; inputs=read(d/'input.json')
    with closing(ctl.connect()) as db: events=eyes.events(db)
    failure=next(e for e in events if e['id']==original+'-call:closed')
    assert failure['data']['status']=='FAILED' and not (d/'raw.json').exists()
    a=d/'retry.json'
    if not a.exists():
        write(a,dict(source=bind(d/'assignment.json'),original_input=bind(d/'input.json'),failure=failure,request=req,reason='RUNTIME_ENDED during initialize, before a review reply. Retry with authenticated runtime available.',additional_calls=1,automatic_retries=0))
    if not any(e['id']==new for e in events):
        eyes.authorize_calls(ctl,bind(a),1,'production',new)
    result=eyes.run_frozen(ctl,new,inputs['prompt'],inputs['images'],Path(tempfile.mkdtemp(prefix='mf-crowd-context-',dir='/private/tmp')),Path.cwd()/d/'raw.json',new+'-call',request=req)
    print({k:v['status'] for k,v in eyes.cell_rows(result['result']).items()},flush=True)
    eyes.observe(ctl,req,result['result'],new+'-call',new+'-obs')
if __name__=='__main__':
    with scope():run()
