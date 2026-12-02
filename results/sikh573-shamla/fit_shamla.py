"""Run the photo-grounded released-shamla proof on the retained rider."""
from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
import produce as p
import fit
from movie_factory import ordered_units555 as units, production_knowledge as pk
from movie_factory.adapters.blender import sikh_rider_loft as loft

D=Path('results/sikh573-shamla')
A=D/'director.txt'
photo=Path('results/sikh572-shamla/director-photo.jpg')
base=Path('.runtime/factory-native/sikh552-rider-face-turban-c307-meridians568-dress/scene.blend')
target='The single released indigo panel emerges from behind the right ear, spreads over the shoulder into broad vertical folds with an uneven hem down the chest, and keeps the fixed C307 crown and covered endpoint.'
reason='Replace the short pointed fall with the gathered shoulder course in the mirrored photograph. Use the existing joined edge and shoulder support, and test panel breadth and contact before changing any covered-fold construction.'
extra=[319,323,336,337,338,342]
args=(p.bind(base),loft.SHAMLA_EDIT,'shamla573',reason,extra)
view_ids=['dress','front','right','rear','shoulder-released','shoulder-rear','shoulder-profile','shoulder-covered','reveal']
anchors={'source':('Broad hanging body and broken hem',336),'portrait_form':('Visible exit beside ear',310),'opposite_form':('Supported profile and rear of attachment',342),'brow':('Frozen crown, covered endpoint and beard',337)}
def stages(*args):
    spec=p.stages(*args);strat=spec['STRATEGIZING'];b=strat['brief']
    b.update(intent=target,scope='Released panel from the fixed C307 right-ear seam to the shoulder and upper chest.',strategy=reason,early_proof='Compare the gathered shoulder and full hem with the mirrored photograph, with rear and covered controls.',audience_result=target,checkpoint569='shamla573-window')
    b['work_unit'].update(id='released_shamla_fit',allowed_domains=['released length and folds below the seam','visibility of the neutral fitting form'],primary_outcome=target)
    b['work_unit']['positive_criteria'][0].update(reference_feature=target,failure='Narrow twisted string, missing shoulder turn, disconnected panel, hovering fabric, clipped hem or changed crown.')
    b['requirements'][0]['criterion']=target
    b['production_contract397']['criteria'][0]['anchor']=target
    b['quality511']['evidence_conditions'][p.CRIT]={k:[dict(subject=name,frame=f,engine='CYCLES',view=p.rh.VIEW,width=768,height=768,samples=16)] for k,(name,f) in anchors.items()}
    b['learning_transfer517']['derivations'][0].update(observable_target=target,mechanism=reason,applicability='The photograph supplies the released silhouette and gravity; costume, handedness and camera remain those of our rider.',failure_probe='A fitting cropped at beard height could hide both a floating panel and a pointed hem.',influence_regions=['ear junction','jaw and cheek','shoulder contact','covered cloth and crown'])
    b['parent_package554']['authority']=p.bind(A)
    if (D/'order.json').exists():
        order=p.load(D/'order.json');b['micro_unit555']=dict(unit='released_shamla',definition=p.bind(D/'order.json'))
        b['parent_package554']['outcomes']=[u['name'] for u in order['units']]
    for src in (A,photo,D/'references.md',D/'window.json','results/sikh572-shamla/fitting-target.md',D/'order.json'):
        if Path(src).exists():
            r=p.bind(src);b['source_bindings'][r['path']]=r
    if p.c.governance_status(p.TASK)['checkpoint']['window']=='shamla573-shoulder':
        b['checkpoint569']='shamla573-shoulder'
        ref=p.bind(D/'followup.json');b['source_bindings'][ref['path']]=ref
    b['expert_plan']['challenge']['plan_digest']=p.ep.plan_digest(b)
    return spec

with p.scope():
    p.crown_plan.views[:]=view_ids+(['covered'] if (D/'matched-covered-view.txt').exists() else [])
    p.crown_plan.auth=p.bind(A);p.crown_plan.target=target
    rule=p.load('docs/knowledge/checkpoints/methods.json')['tasks'][p.TASK]
    p.write(D/'window.json',dict(hypothesis=reason,coverage=view_ids,target='cloth surface and free-end connection',protected=rule['protected'],falsifier='A detached or narrow strip, unsupported underside, shifted crown or visible loss of the layered broad fall.'))
    if sys.argv[1]=='prepare':
        reg=Path('docs/knowledge/checkpoints/reallocations.json')
        p.c.governance(p.TASK,'checkpoint_reallocate',dict(registry=p.bind(reg),entry='shamla573'),'shamla573-director-pivot')
        p.c.governance(p.TASK,'checkpoint_open',dict(method='fit-released-shamla',limit=6,plan=p.bind(D/'window.json')),'shamla573-window')
        with p.c.connect() as con:
            bound,prior,cleared=units.chain(p.ROOT,con,p.c.state(p.TASK))
        if not (D/'order.json').exists():
            assert not cleared
            recipe=dict(operation='nihang_patch',edits=[loft.SHAMLA_EDIT],frame=310,**p.rh.PROFILE)
            unit=dict(name='released_shamla',target=target,references=[p.bind(photo),p.bind(D/'references.md'),p.bind('results/sikh572-shamla/fitting-target.md')],edit_recipes=[pk.digest(recipe)])
            p.write(D/'order.json',dict(task=p.TASK,previous=bound,authority=p.bind(A),units=[unit,*prior['units']]))
        order=p.load(D/'order.json')
        units.register(p.c,p.TASK,p.bind(D/'order.json'),'shamla573-order',prepend_to=order['previous'])
        brief=stages(*args)['STRATEGIZING']['brief']
        if p.c.state(p.TASK)['cycle']==315:
            p.c.revise(p.TASK,brief,p.bind(A),reason,'shamla573-fit-revision')
    elif sys.argv[1]=='followup':
        window=p.load(D/'window.json')
        test='Hold the right-ear origin and covered form fixed. Compare an integrated shoulder contact surface, diagonal top folds and folded-back bottom selvage against the mirrored positive at all four angles.'
        window.update(responds_to='shamla573-judge-318',discriminating_test=test,hypothesis='The stiff strip came from front-facing transverse sections, the abrupt lateral bend and an atlas stretched across the free end.')
        p.write(D/'followup.json',window)
        p.c.governance(p.TASK,'checkpoint_open',dict(method='fit-released-shamla',limit=6,plan=p.bind(D/'followup.json')),'shamla573-shoulder')
        if p.c.state(p.TASK)['cycle']==318:
            p.c.revise(p.TASK,stages(*args)['STRATEGIZING']['brief'],p.bind(A),test,'shamla573-shoulder-revise')
    elif sys.argv[1]=='render':
        p.articulate.stages_for=stages;p.articulate.A=A
        saved=fit.admit;fit.admit=lambda:saved('shamla573-admission-'+str(p.c.state(p.TASK)['cycle']))
        from shamla_retro import admit
        p.articulate.admit_change=admit
        p.articulate.dispatch_stage(*args)
