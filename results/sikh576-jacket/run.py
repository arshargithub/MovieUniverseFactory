from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
import produce as p
import fit
from movie_factory import ordered_units555 as units, production_knowledge as pk
from movie_factory.adapters.blender import sikh_rider_loft as loft
D=Path('results/sikh576-jacket')
A=D/'director.txt'; baseline=Path('.runtime/factory-native/sikh552-rider-face-turban-c307-meridians568-dress/scene.blend')
film=Path('.runtime/factory-native/sikh-takeoff-continuous-c7-contact-finish/scene.blend')
target='A seated rider in a dark wrapped jacket can reach across to his left ear; his shoulder, sleeve, collar and leather stay coherent at the actual approach and uncover camera angles.'
why='Use one garment surface weighted to the editable donor skeleton. Show the fitted shirt, collar and bandolier in both poses. The actual camera positions, four-way shoulder and cuff checks and a frozen head distinguish fitting from motion acceptance.'
args=(p.bind(baseline),loft.JACKET_EDIT,'jacket576',why,[])
names=['dress','front','left','right','rear']
def stages(*aa):
    spec=p.stages(*aa);b=spec['STRATEGIZING']['brief']
    for k in ('intent','audience_result'):b[k]=target
    b.update(scope='Skinned shoulder, jacket, collar and sleeves at the mounted approach and right-hand cross reach.',early_proof=target,strategy=why,checkpoint569=(p.c.governance_status(p.TASK)['checkpoint']['window'] or 'jacket576-body-window'))
    b['requirements'][0]['criterion']=target
    b['work_unit'].update(id='seated_jacket_shoulder',primary_outcome=target,allowed_domains=['neutral jacket and transferred weights','shoulder and arm fit','reversible two-pose rider and camera proof'])
    b['work_unit']['positive_criteria'][0].update(reference_feature=target,failure='Neck or elbow breakthrough, missing or stiff sleeve, detaching strap or reaching with the wrong hand.')
    b['production_contract397']['criteria'][0].update(anchor=target,invalidation='Missing shoulder or cuff, wrong camera, wrong-side reach or broken collar.')
    b['expert_plan']['methods'][p.CRIT].update(method=why,early_proof=target) if 'methods' in b['expert_plan'] else None
    b['learning_transfer517']['derivations'][0].update(observable_target=target,mechanism=why,influence_regions=['neck seam','both deltoids and sleeves','crossed arm at the ear','head, bars and strap'])
    for f in [A,D/'strategy.md',D/'order.json',D/'window.json',D/'edit-framing.jpg',D/'task.json',film,'results/sikh575-body/disposition.md']:
        ref=p.bind(f);b['source_bindings'][ref['path']]=ref
    b['parent_package554']=dict(authority=p.bind(A),outcomes=[u['name'] for u in p.load(D/'order.json')['units']])
    b['micro_unit555']=dict(unit='seated_jacket',definition=p.bind(D/'order.json'))
    b['expert_plan']['challenge']['plan_digest']=p.ep.plan_digest(b)
    return spec
with p.scope():
    c=p.c;task=p.TASK;reg=Path('docs/knowledge/checkpoints/reallocations.json')
    p.crown_plan.views[:]=names;p.crown_plan.auth=p.bind(A);p.crown_plan.target=target
    if sys.argv[1]=='prepare':
        prev=p.bind('results/sikh574-cloth/order.json')
        recipe=dict(operation='nihang_patch',frame=310,edits=[loft.JACKET_EDIT],**p.rh.PROFILE)
        unit=dict(name='seated_jacket',target=target,references=[p.bind('.runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png'),p.bind(D/'edit-framing.jpg'),p.bind('results/sikh575-body/seated-pose-329.jpg')],edit_recipes=[pk.digest(recipe)])
        p.write(D/'order.json',dict(task=task,previous=prev,authority=p.bind(A),units=[unit,*p.load(prev['path'])['units']]))
        prev_rule=p.load(reg)['shamla574']
        p.write(D/'disposition329.json',dict(task=task,cycle=329,reason='method_stop',disposition=p.bind('results/sikh575-body/disposition.md'),critic=p.bind('results/sikh574-cloth/c329-pattern/independent/receipt.json')))
        inv=dict(remaining_work=target,observed_rate='Two retired endpoint trials had no retained wardrobe clearance.',alternative=why,opportunity_cost='Further still cloth edits cannot establish a deforming shoulder.')
        p.write(D/'investment.json',inv)
        c.governance(task,'checkpoint_investment',dict(method='material-pattern-on-collar',decision='pivot',review=p.bind(D/'investment.json')),'jacket576-investment')
        registry=p.load(reg);registry['jacket576']=dict(prev_rule,after='shamla574-judge-329',director=p.bind(A),disposition=p.bind(D/'disposition329.json'),method='skinned-garment-on-riding-rig',recipe=recipe['edits'],limit=5,total_limit=12)
        # The registered pattern format takes an edits object, matching the previous envelope.
        registry['jacket576']['recipe']=dict(edits=recipe['edits'])
        p.write(reg,registry)
        c.governance(task,'checkpoint_reallocate',dict(registry=p.bind(reg),entry='jacket576'),'jacket576-reallocate')
        w=p.load('results/sikh575-body/window.json');w.update(hypothesis=why,responds_to='shamla574-judge-329',discriminating_test=target,coverage=['mounted actual cameras','both sleeve states','neck and shoulder contact','retained actor identity'])
        p.write(D/'window.json',w)
        c.governance(task,'checkpoint_open',dict(method='skinned-garment-on-riding-rig',limit=5,plan=p.bind(D/'window.json')),'jacket576-body-window')
        units.register(c,task,p.bind(D/'order.json'),'jacket576-order',prepend_to=prev)
        if c.state(task)['cycle']==329:
            brief=stages(*args)['STRATEGIZING']['brief']
            c.revise(task,brief,p.bind(A),why,'jacket576-ground-and-revise')
    elif sys.argv[1]=='render':
        p.articulate.stages_for=stages;p.articulate.A=A
        orig=fit.admit;fit.admit=lambda:orig('jacket576-stage-'+str(c.state(task)['cycle']))
        sys.path.insert(0,'results/sikh574-cloth')
        from jacket_retro import admit
        p.articulate.admit_change=admit
        p.articulate.dispatch_stage(*args)
