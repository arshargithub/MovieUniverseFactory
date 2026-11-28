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
    assert state['cycle']==114
    step='supported_read:body'
    refs=[read(P/'quiet-edge/support-review/independent-input.json')['references'][0]]
    specs=[
        ('native-film-placement','intended',[step],D/'native-cut-1.png'),
        ('native-film-recovery','intended',[step],D/'native-cut-2.png'),
        ('evaluated-stance-and-pelvis','control',[step],D/'contact-control.jpg'),
        ('whole-person-three-quarter','revealing',[step],D/'isolated-transfer.jpg'),
        ('prior-and-current-matched-poses','control',[step],D/'head-and-sash.jpg'),
        ('actual-rider-and-guards','intended',[step],D/'passage-control.jpg')]
    views=[dict(id=k,role=r,cells=c,image=bind(f)) for k,r,c,f in specs]
    domain='Rightward step by the foreground guard at the inside edge of the right bank, beside the open lane. He is near image centre with his back to the film camera and an ochre sash. Judge his receiving step as the lane opens in Sikh 384 to 403. Check whether the head, shoulders and gold sash make a small, unobtrusive adjustment while the knees and feet still transfer the body. Check the changed amount against the rejected C112 film in the two-row matched sheet, posture under the clothes, gaze, props, and the return at 404. Flag freezing, skating or arm/upper-body rocking. Calibrate to visible human movement and scale. Sampled pictures only.'
    candidate=dict(version='C114 quiet upper carriage in the Sikh edit',artifacts={'film':bind(D/'crowd-clearance-numbered.mp4'),**{v['id']:v['image'] for v in views}})
    packet=eyes.packet_from_state(state,candidate,domain,'01a0878c-e7a2-75e0-873c-c31d97f879a1',views,refs,{'supported_read'})
    out=D/'contact-critic'
    out.mkdir(exist_ok=True)
    eid='quiet-pose114-contact-critic'
    assignment=out/'assignment.json'
    if not assignment.exists():
        write('contact-critic/assignment.json',dict(task=state['task'],cycle=114,scope=domain,source=bind('.runtime/requests/crowd-quiet-upper-after112.txt'),supplement=bind(D/'additional-review-evidence.json'),candidate=candidate['artifacts']['film'],calls=1,purpose='production',provider='Tool-free ChatGPT-authenticated Sol 6.1 High.'))
    with closing(controller.connect()) as db:
        grants=eyes.events(db)
    if not any(e['kind']=='call_grant' and e['id']==eid for e in grants):
        eyes.authorize_calls(controller,bind(assignment),1,'production',eid)
    request=eyes.prepare(controller,packet,eid+'-packet')
    write('contact-critic/request.json',dict(request=request))
    prompt,imgs=eyes.model_input(packet)
    write('contact-critic/input.json',dict(prompt=prompt,images=imgs))
    result=out/'raw.json'
    if not result.exists():
        eyes.run_frozen(controller,eid,prompt,imgs,Path(tempfile.mkdtemp(prefix='mf-camera-',dir='/private/tmp')),Path.cwd()/result,eid+'-call',request=request)
    response=read(result)['result']
    print({k:v['status'] for k,v in eyes.cell_rows(response).items()},flush=True)
    eyes.observe(controller,request,response,eid+'-call',eid+'-observations')

if __name__=='__main__':
    with scope():run()
