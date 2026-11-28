"""Ask a separate reviewer to judge the projected action at movie scale."""
from contextlib import closing
from pathlib import Path
import tempfile
from movie_factory import output_review485 as eyes, production_workflow as wf
from movie_factory.hash_validation479 import scope
from proof import D,P,bind,read,write

def run():
    controller=wf.Controller(Path.cwd(),'.runtime/factory-entry.sqlite3')
    state=controller.state('sikh-crowd-continuous')
    assert state['cycle']==111
    step='supported_read:body'
    face='group_read:front_faces'
    turn='group_read:passing_body'
    refs=[read(P/'quiet-edge/support-review/independent-input.json')['references'][0],
          read(P/'clean-departure/schema-review/independent-input.json')['references'][0]]
    specs=[
        ('opening-in-film-camera','intended',[step,face,turn],D/'opening-film.jpg'),
        ('opening-at-closer-scale','revealing',[step,turn],D/'performance-strip.jpg'),
        ('support-in-motion','revealing',[step],D/'boot-and-hip.jpg'),
        ('before-opening-through-next-shot','intended',[step,face,turn],D/'integrated-cut.jpg'),
        ('reverse-and-departure','revealing',[face,turn],P/'clearance-through-departure/departure.jpg'),
        ('departure-stance','revealing',[turn],P/'clean-departure/support-review/support-and-stance.jpg')]
    views=[dict(id=k,role=r,cells=c,image=bind(f)) for k,r,c,f in specs]
    domain='Actual change in audience coverage during Sikh frames 384 through 403 and cut to 404. Evaluate both sides making room and whether the short step shows its support. Existing departure images provide context. Film stills only.'
    candidate=dict(version='C111 optical reframe in the Sikh clearance cut',artifacts={'film':bind(D/'crowd-clearance-numbered.mp4'),**{v['id']:v['image'] for v in views}})
    packet=eyes.packet_from_state(state,candidate,domain,'01a0878c-e7a2-75e0-873c-c31d97f879a1',views,refs,{'supported_read','group_read'})
    out=D/'independent'
    out.mkdir(exist_ok=True)
    eid='two-bank-camera111-critic'
    assignment=out/'assignment.json'
    if not assignment.exists():
        write('independent/assignment.json',dict(task=state['task'],cycle=111,scope=domain,source=bind('.runtime/requests/crowd-left-camera-after110.txt'),candidate=candidate['artifacts']['film'],calls=1,purpose='production',provider='Tool-free ChatGPT-authenticated Sol 6.1 High.'))
    with closing(controller.connect()) as db:
        grants=eyes.events(db)
    if not any(e['kind']=='call_grant' and e['id']==eid for e in grants):
        eyes.authorize_calls(controller,bind(assignment),1,'production',eid)
    request=eyes.prepare(controller,packet,eid+'-packet')
    write('independent/request.json',dict(request=request))
    prompt,imgs=eyes.model_input(packet)
    write('independent/input.json',dict(prompt=prompt,images=imgs))
    result=out/'raw.json'
    if not result.exists():
        eyes.run_frozen(controller,eid,prompt,imgs,Path(tempfile.mkdtemp(prefix='mf-camera-',dir='/private/tmp')),Path.cwd()/result,eid+'-call',request=request)
    response=read(result)['result']
    print({k:v['status'] for k,v in eyes.cell_rows(response).items()},flush=True)
    eyes.observe(controller,request,response,eid+'-call',eid+'-observations')

if __name__=='__main__':
    with scope():run()
