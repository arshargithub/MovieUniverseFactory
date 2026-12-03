"""Run the photo-grounded released-shamla proof on the retained rider."""
from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
import produce as p
import fit
from movie_factory import ordered_units555 as units, production_knowledge as pk
from movie_factory.adapters.blender import sikh_rider_loft as loft

D=Path('results/sikh574-cloth')
refs=Path('results/sikh573-shamla/references.md')
A=D/'director.txt'
photo=Path('results/sikh572-shamla/director-photo.jpg')
base=Path('.runtime/factory-native/sikh552-rider-face-turban-c307-meridians568-dress/scene.blend')
target='One broad panel seats under the crown in both wearing states, wraps the lower face to the far ear, and falls onto a dark cross-front shoulder in uneven layers like the Director photograph.'
reason='Use a measured rectangular material grid with a common gathered root. Test both endpoints on the original head and a provisional shoulder garment with the diagonal belt. The stills cannot qualify uncover animation.'
extra=[319,323,336,337,338,342]
args=(p.bind(base),loft.PATTERN_EDIT,'shamla574',reason,extra)
view_ids=['dress','front','right','rear','shoulder-released','shoulder-rear','shoulder-profile','shoulder-covered','reveal']
anchors={'source':('Broad hanging body and broken hem',336),'portrait_form':('Visible exit beside ear',310),'opposite_form':('Supported profile and rear of attachment',342),'brow':('Frozen crown, covered endpoint and beard',337)}
def stages(*args):
    spec=p.stages(*args);strat=spec['STRATEGIZING'];b=strat['brief']
    b.update(intent=target,scope='Shared gathered crown course, released panel, covered endpoint, and upper collar fitting section.',strategy=reason,early_proof='Compare the gathered shoulder and full hem with the mirrored photograph, with rear and covered controls.',audience_result=target,checkpoint569='shamla574-window')
    b['work_unit'].update(id='fixed_width_shamla_fit',allowed_domains=['released and covered cloth geometry','gathered root under crown','prototype collar and shoulder belt'],primary_outcome=target)
    b['work_unit']['positive_criteria'][0].update(reference_feature=target,failure='Narrow twisted string, missing shoulder turn, disconnected panel, hovering fabric, clipped hem or changed crown.')
    b['requirements'][0]['criterion']=target
    b['production_contract397']['criteria'][0]['anchor']=target
    b['quality511']['evidence_conditions'][p.CRIT]={k:[dict(subject=name,frame=f,engine='CYCLES',view=p.rh.VIEW,width=768,height=768,samples=16)] for k,(name,f) in anchors.items()}
    b['learning_transfer517']['derivations'][0].update(observable_target=target,mechanism=reason,applicability='The photograph supplies the released silhouette and gravity; costume, handedness and camera remain those of our rider.',failure_probe='A fitting cropped at beard height could hide both a floating panel and a pointed hem.',influence_regions=['ear junction','jaw and cheek','shoulder contact','covered cloth and crown'])
    b['parent_package554']['authority']=p.bind(A)
    if (D/'order.json').exists():
        order=p.load(D/'order.json');b['micro_unit555']=dict(unit='fixed_width_shamla',definition=p.bind(D/'order.json'))
        b['parent_package554']['outcomes']=[u['name'] for u in order['units']]
    for src in (A,photo,refs,D/'strategy.md',D/'fixed-panel.json',D/'layered-panel.json',D/'tucked-panel.json',D/'gravity-panel.json',Path('results/sikh575-body/director.txt'),Path('results/sikh575-body/source-register.json'),Path('results/sikh575-body/reach.json'),'.runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png',D/'window.json','results/sikh572-shamla/fitting-target.md',D/'order.json'):
        if Path(src).exists():
            r=p.bind(src);b['source_bindings'][r['path']]=r
    if p.c.governance_status(p.TASK)['checkpoint']['window']=='shamla575-seated-donor':
        b['checkpoint569']='shamla575-seated-donor'
        b['work_unit']['allowed_domains']+=['CC0 body donor in a seated fitting, cross collar and bandolier']
        b['strategy']='Pose the native core MPFB donor to the existing drag bar and foot-rest coordinates and fit the cloth over its shoulder. Verify crown, wrap, garment contact and bilateral physical reach.'
        for f in ['results/sikh575-body/window.json','results/sikh575-body/strategy.md']:
            ref=p.bind(f);b['source_bindings'][ref['path']]=ref
    b['expert_plan']['challenge']['plan_digest']=p.ep.plan_digest(b)
    return spec

with p.scope():
    p.crown_plan.views[:]=view_ids+['covered']
    p.crown_plan.auth=p.bind(A);p.crown_plan.target=target
    rule=p.load('docs/knowledge/checkpoints/methods.json')['tasks'][p.TASK]
    p.write(D/'window.json',dict(hypothesis=reason,coverage=view_ids,target='cloth surface and free-end connection',protected=rule['protected'],falsifier='A detached or narrow strip, unsupported underside, shifted crown or visible loss of the layered broad fall.'))
    if sys.argv[1]=='prepare':
        reg=Path('docs/knowledge/checkpoints/reallocations.json')
        p.c.governance(p.TASK,'checkpoint_reallocate',dict(registry=p.bind(reg),entry='shamla574'),'shamla574-director-pivot')
        p.c.governance(p.TASK,'checkpoint_open',dict(method='material-pattern-on-collar',limit=6,plan=p.bind(D/'window.json')),'shamla574-window')
        with p.c.connect() as con:
            bound,prior,cleared=units.chain(p.ROOT,con,p.c.state(p.TASK))
        if not (D/'order.json').exists():
            assert not cleared
            recipe=dict(operation='nihang_patch',edits=[loft.PATTERN_EDIT],frame=310,**p.rh.PROFILE)
            unit=dict(name='fixed_width_shamla',target=target,references=[p.bind(photo),p.bind('.runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png'),p.bind(refs),p.bind('results/sikh572-shamla/fitting-target.md')],edit_recipes=[pk.digest(recipe)])
            p.write(D/'order.json',dict(task=p.TASK,previous=bound,authority=p.bind(A),units=[unit,*prior['units']]))
        order=p.load(D/'order.json')
        units.register(p.c,p.TASK,p.bind(D/'order.json'),'shamla574-order',prepend_to=order['previous'])
        brief=stages(*args)['STRATEGIZING']['brief']
        if p.c.state(p.TASK)['cycle']==324:
            p.c.revise(p.TASK,brief,p.bind(A),reason,'shamla574-fit-revision')
    elif sys.argv[1]=='render':
        p.articulate.stages_for=stages;p.articulate.A=A
        saved=fit.admit;fit.admit=lambda:saved('shamla574-admission-'+str(p.c.state(p.TASK)['cycle']))
        from fit_retro import admit
        p.articulate.admit_change=admit
        p.articulate.dispatch_stage(*args)
