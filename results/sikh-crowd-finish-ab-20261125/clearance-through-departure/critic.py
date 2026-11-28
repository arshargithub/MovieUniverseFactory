"""Register one separate still-image read of the actual assembled edit."""
from pathlib import Path
from contextlib import closing
import tempfile
from movie_factory import output_review485 as eyes, production_workflow as wf
from movie_factory.hash_validation479 import scope
from conform import D,P,read,write,bind

def run():
    ctl=wf.Controller(Path.cwd(),'.runtime/factory-entry.sqlite3')
    task='sikh-crowd-continuous'
    state=ctl.state(task)
    assert state['cycle']==110
    ref_step=read(P/'quiet-edge/support-review/independent-input.json')['references'][0]
    ref_head=read(P/'clean-departure/schema-review/independent-input.json')['references'][0]
    step='supported_read:body'; face='group_read:front_faces'; body='group_read:passing_body'
    views=[dict(id=name,role=role,cells=cells,image=bind(file)) for name,role,cells,file in [
        ('cut-403-to-404-and-bike-passage','intended',[step,face,body],D/'cut-and-corridor.jpg'),
        ('edge-guard-384-to-402','revealing',[step],D/'opening-step.jpg'),
        ('step-body-fixed-angle','revealing',[step],P/'quiet-edge/whole-person.jpg'),
        ('faces-as-rider-approaches','revealing',[face],D/'gaze.jpg'),
        ('motorcycle-departure','intended',[face,body],D/'departure.jpg'),
        ('far-guard-turn-and-both-feet','revealing',[body],P/'clean-departure/support-review/support-and-stance.jpg')]]
    candidate=dict(version='C110 in the retained earlier-cut Sikh edit, 360 to 521',artifacts={'film':bind(D/'crowd-clearance-numbered.mp4'),**{v['id']:v['image'] for v in views}})
    domain='Does the visible beginning of the guards giving way lead into the motorcycle passage? Read the edge guard, road opening, facial attention, foot support and turning bodies across the edited camera coverage. Person on motorcycle remains a stand-in. Still-frame assessment only.'
    pk=eyes.packet_from_state(state,candidate,domain,'01a0878c-e7a2-75e0-873c-c31d97f879a1',views,[ref_step,ref_head],{'supported_read','group_read'})
    out=D/'independent';out.mkdir(exist_ok=True)
    authority=out/'assignment.json';event='clearance-context110-continuity-critic'
    if not authority.exists():
        write(authority,dict(task=task,cycle=110,scope=domain,source=bind('.runtime/requests/crowd-clearance-departure-c110-in-context.txt'),builder=bind(D/'builder.json'),candidate=candidate['artifacts']['film'],calls=1,purpose='production',provider='Tool-free ChatGPT-authenticated Sol 6.1 High; local project film/reference evidence only.'))
    with closing(ctl.connect()) as db: grants=eyes.events(db)
    if not any(e['kind']=='call_grant' and e['id']==event for e in grants):
        eyes.authorize_calls(ctl,bind(authority),1,'production',event)
    req=eyes.prepare(ctl,pk,event+'-packet')
    write(out/'request.json',dict(request=req))
    prompt,imgs=eyes.model_input(pk)
    write(out/'input.json',dict(prompt=prompt,images=imgs))
    result=out/'raw.json'
    if not result.exists():
        eyes.run_frozen(ctl,event,prompt,imgs,Path(tempfile.mkdtemp(prefix='mf-crowd-context-',dir='/private/tmp')),Path.cwd()/result,event+'-call',request=req)
    result=read(result)['result']
    print({k:v['status'] for k,v in eyes.cell_rows(result).items()},flush=True)
    eyes.observe(ctl,req,result,event+'-call',event+'-observations')
if __name__=='__main__':
    with scope():run()
