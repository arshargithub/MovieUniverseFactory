"""Admit the continuous cloth studio study and render the same derivative in each view."""
import sys
from pathlib import Path
sys.path.insert(0,'results/sikh565-crown')
import produce as p
import fit
from movie_factory import production_knowledge as pk
from movie_factory.adapters.blender import sikh_rider_loft as loft
from contextlib import closing

D=Path('results/sikh570-winding')
A=D/'director.txt'
TARGET='A continuous outer winding matches both temple points, the oblique portrait and the true-side slope while preserving forehead contact and the released end.'
rule=p.load('docs/knowledge/checkpoints/methods.json')['tasks'][p.TASK]
parent=rule['baseline']
reason=p.load('results/workflow569/winding-window.json')['falsifier']
slug='ribbon570'

def stages(*args):
    spec=p.stages(*args)
    b=spec['STRATEGIZING']['brief']
    b.update(checkpoint569='workflow569-winding-initial',intent=TARGET,audience_result=TARGET,
        scope='Continuous exposed indigo cloth, temple tips and connections across front, side and back.',
        early_proof='Measure registered frontal width and both temple locations, then inspect unobscured opposite, portrait, rear and both wearing poses.')
    b['requirements'][0]['criterion']=TARGET
    b['work_unit'].update(primary_outcome=TARGET,allowed_domains=['exposed indigo cloth winding and its support at the temples'])
    b['work_unit']['positive_criteria'][0].update(reference_feature=TARGET,failure=reason)
    b['production_contract397']['criteria'][0]['anchor']=TARGET
    b['parent_package554']['authority']=p.bind(A)
    follow=p.c.governance_status(p.TASK)['checkpoint']['window']=='winding570-traced'
    if follow:
        b['checkpoint569']='winding570-traced'
        for ref in [p.bind(D/'followup.json'),p.bind(D/'course.npz')]:
            b['source_bindings'][ref['path']]=ref
    if (D/'order.json').exists():
        order=p.load(D/'order.json')
        b['parent_package554']['outcomes']=[u['name'] for u in order['units']]
        b['micro_unit555']={'unit':'cloth_winding','definition':p.bind(D/'order.json')}
        b['source_bindings'][str(D/'order.json')]=p.bind(D/'order.json')
    for f in (A,'results/workflow569/winding-window.json','results/sikh568-rider/c307-surface/independent/receipt.json','results/sikh568-rider/c309-surface/independent/receipt.json'):
        ref=p.bind(f);b['source_bindings'][ref['path']]=ref
    b['expert_plan']['challenge']['plan_digest']=p.ep.plan_digest(b)
    return spec

with p.scope():
    if 'profile' not in p.crown_plan.views:p.crown_plan.views.insert(4,'profile')
    p.crown_plan.target=TARGET
    p.crown_plan.auth=p.bind(A)
    args=(parent,loft.WINDING_EDIT,slug,reason,[319,323])
    spec=stages(*args)
    b=spec['STRATEGIZING']['brief']
    state=p.c.state(p.TASK)
    if sys.argv[1]=='final-fit':
        why='C314 restores the forehead opening, but the independent review still finds a split dominant diagonal, a blunt upper end and a tight lower rear contour. Use the final slot in the existing trial to tuck adjacent passes under the uninterrupted diagonal, return the top selvage, register both tips and round the nape.'
        if state['cycle']==314:p.c.revise(p.TASK,b,p.bind(A),why,'winding570-final-trace')
    elif sys.argv[1]=='followup':
        small=p.load('results/workflow569/winding-window.json')
        small.update(responds_to='winding570-judge-313',discriminating_test='Hold cameras and C307 source fixed. Route alternating bias turns over the registered brow outline, project the actual cloth dye through its UVs, then compare both tip errors, rear crossover and brow opening.',hypothesis='The previous blunt frontal arch came from mapping every winding to the complete lower support and using a single course inclination.')
        p.write(D/'followup.json',small)
        p.c.governance(p.TASK,'checkpoint_open',dict(method='continuous-winding',limit=2,plan=p.bind(D/'followup.json')),'winding570-traced')
        b=stages(*args)['STRATEGIZING']['brief']
        if state['cycle']==313:p.c.revise(p.TASK,b,p.bind(A),small['discriminating_test'],'winding570-followup-revise')
    elif sys.argv[1]=='order':
        from movie_factory import ordered_units555 as units
        with p.c.connect() as con:
            bound,prior,clear=units.chain(p.ROOT,con,state)
        if not (D/'order.json').exists():
            assert not clear
            unit=dict(name='cloth_winding',target=TARGET,references=prior['units'][0]['references'],
                      edit_recipes=[pk.digest(p.load(spec['STRATEGIZING']['steps'][0]['native_recipe']['path']))])
            p.write(D/'order.json',dict(task=p.TASK,authority=p.bind(A),previous=bound,units=[unit,*prior['units']]))
        order=p.load(D/'order.json')
        units.register(p.c,p.TASK,p.bind(D/'order.json'),'winding570-unit-order',prepend_to=order['previous'])
        b=stages(*args)['STRATEGIZING']['brief']
        if state['cycle']==310:
            p.c.revise(p.TASK,b,p.bind(A),'Register the continuous winding test before the existing ordered units. Preserve the C310 pre-dispatch rejection.','winding570-ordered-brief')
    elif sys.argv[1]=='storage-retry':
        from movie_factory import retrospective as retro
        failure=p.load(p.OUT/'ribbon570-c312-dress-run.json')
        assert failure['status']=='FAILED' and 'diskutil' in failure['error']
        msg='The restricted process could not query the mounted production volume. The candidate never reached Blender. Repeat the same cloth recipe through the admitted launcher with OS access.'
        witness=D/'storage312.json'
        p.write(witness,dict(dressed_identity=False,failure=p.bind(p.OUT/'ribbon570-c312-dress-run.json'),observation=msg))
        ev=dict(before=p.bind(D/'before-cycle310-evidence.json'),after=p.bind(witness))
        with closing(p.c.connect()) as con:
            ids={v['key']:i for i,v in retro.fresh(con,state)['interventions'].items() if v['effect_required'] and 'result' not in v}
        eid='winding570-storage312'
        if ids and state['cycle']==312:
            p.c.retrospective(p.TASK,'outcome',dict(role='technical',attempt=eid,evidence=ev,observations=[dict(requirement=k,status='NOT_TESTED',observation=msg) for k in ids]),eid)
            for k,i in ids.items():
                a=dict(admission_event=i,outcome_event=eid,result='inconclusive',observation=msg,evidence=ev,quality511=dict(actual=msg,signal='dressed_identity',witness=ev['after']),intervention517=dict(category='implementation',hypothesis='Real folds will read from multiple views.',prediction=TARGET,counterfactual='A failed launch cannot distinguish winding designs.',signal='dressed_identity',before=dict(evidence=ev['before'],selector=['dressed_identity'],observed=False),after=dict(evidence=ev['after'],selector=['dressed_identity'],observed=False)))
                p.c.retrospective(p.TASK,'evaluate',dict(key=k,evaluation=a),eid+k+'-effect')
        if state['cycle']==312:p.c.revise(p.TASK,b,p.bind(A),msg,'winding570-storage-revision')
    elif sys.argv[1]=='qualify-handler':
        if state['cycle']==311:
            p.c.revise(p.TASK,b,p.bind(A),'Reviewed and tested exact cloth-winding operation contract after its pre-dispatch rejection. Preserve all prior charges and the same parent.','winding570-native-contract')
    elif sys.argv[1]=='revise':
        packet=pk.task_packet(p.ROOT,p.load(p.OUT/'knowledge-task.json'))
        assert packet['packet_digest']==state['direction']['knowledge_digest']
        p.write(D/'packet.json',packet)
        if state['cycle']==309:
            p.c.revise(p.TASK,b,p.bind(A),'Reviewed new checkpoint controller and exact winding handler. Retain C309 failure and original allocation. '+reason,'winding570-replan-original')
        print(p.c.state(p.TASK)['cycle'])
    elif sys.argv[1]=='render':
        assert state['cycle'] in (310,311,312,313,314,315)
        p.articulate.stages_for=stages;p.articulate.A=A
        p.articulate.admit_change=p.crown_plan.admit
        original=fit.admit
        fit.admit=lambda:original('winding570-admission')
        p.articulate.dispatch_stage(*args)
