import sys
from pathlib import Path
sys.path.insert(0,'results/sikh565-crown')
import produce as old
from produce import *
import fit
D=Path('results/sikh567-wrap-and-twirl')
authority=bind(D/'director.txt')
target='A substantial angular wrap matches the registered frontal width, height and temple contact. Its forward crest and the long descending folded cloth read at both quarters. The nape and brow remain seated.'
slug,parent_slug,source_cycle=sys.argv[1],sys.argv[2],int(sys.argv[3])
parent=load(OUT/f'{parent_slug}-c{source_cycle}-dress-run.json')['artifacts']['native']
groom=slug.startswith('twirl')
profile_proof=groom and slug not in ('twirl567','twirlfit567','twirlsweep567')
if profile_proof:crown_plan.views.insert(4,'profile')
if groom:
    change=loft.RIDER554_EDITS[1]
    target='The downhill lip hairs gather into two naturally tapered upturned moustache tips, separated from the beard. The lip opening and reference beard taper read in front and both quarters.'
volume=source_cycle>=271 and not groom
polar=source_cycle>=265 and not groom
reason=(D/('crown-volume.md' if volume else 'turn-strategy.md' if polar else 'strategy.md')).read_text().strip()
if groom:reason=target+' Match the traced outer curls with genuine depth on the native lip, inspecting the reverse and the upper lip.'
if slug=='twirlvalley567':reason=(D/'feathered-lip.md').read_text()
relief=slug.startswith('twirlrelief')
follicles=slug.startswith('twirlfollicle') or relief
if follicles:reason=(D/'follicles.md').read_text()
if relief:reason=(D/'surface_plan.md').read_text()
continuous=slug.startswith('twirlreliefbasegatherfringelocks')
if continuous:reason=(D/'continuous-locks.md').read_text()
lower=slug.endswith('arcbendround567')
if lower:reason=(D/'lower-side-plan.md').read_text()
def plans(*args):
    data=old.stages(*args);b=data['STRATEGIZING']['brief']
    b.update(intent=target,audience_result=target,scope='Upper crown size and rear course construction at three angles; brow and nape carry through.')
    b['work_unit']['primary_outcome']=target;b['requirements'][0]['criterion']=target
    b['production_contract397']['criteria'][0]['anchor']=target
    b['work_unit']['positive_criteria'][0].update(reference_feature=target,failure='Compressed front, generic bulb behind either temple or visible band end.')
    b['quality511']['evidence_conditions'][CRIT]['source'][0]['subject']='Registered frontal crown width and height, diagonal crossover and taper'
    b['output_review485']['whole_form_cells']=[CRIT+':'+s for s in ('source','portrait_form','opposite_form')]
    if groom:
        b['scope']='Moustache from the lip to the lifted free ends, with the beard, head, and cloth as controls.'
        b['micro_unit555']=dict(unit='beard',definition=bind(crown_plan.new))
        b['work_unit'].update(id='rider_dressed_proof',allowed_domains=['moustache outer fibre trajectories and pigment'])
        b['work_unit']['positive_criteria'][0].update(reference_feature=target,failure='Pasted-on lateral bar, downward ends buried in beard, symmetrical rigid hooks, blocked lip or floating fibres.')
        ids={'growth':'Downhill-outward rooted hairs','tips':'Lifted tapered ends on this rider','groom':'Lip aperture, overlap and beard shape from the three angles'}
        b['production_contract397']['criteria'][0].update(cells=list(ids),invalidation='New encroachment on lip, changed beard mass, floating or buried curl at either quarter.')
        b['quality511']['evidence_conditions'][CRIT]={key:[dict(subject=label,frame=f,engine='CYCLES',view=rh.VIEW,width=768,height=768,samples=16) for f in [310,311,312]] for key,label in ids.items()}
        b['output_review485']['whole_form_cells']=[CRIT+':'+key for key in ids]
        b['learning_transfer517']['derivations'][0].update(observable_target=target,influence_regions=['lip and roots','twirl silhouette','beard overlap'],mechanism=reason,applicability='True projected sweep requires a seated bed and a tapered tip with depth.',failure_probe='A downward moustache collides with cheek hairs when viewed in reverse.')
        rr=bind(D/'moustache-target.jpg');b['source_bindings'][rr['path']]=rr
    if slug in ('twirlcurtain567','twirlvalley567') or follicles:
        b['scope']='Mouth corner coverage, tapered wing to beard overlap and lower beard taper under the same face and crown.'
        b['work_unit']['allowed_domains']=['moustache outer fibre trajectories and pigment','descending mouth corner hair','lower beard silhouette below the lip']
        b['production_contract397']['criteria'][0]['invalidation']='Occluded centre of lip, lost curled tips, newly pointed beard, altered fitted head or crown.'
        b['learning_transfer517']['derivations'][0]['influence_regions'].append('lower beard side-to-chin contour')
    if follicles:
        b['work_unit']['allowed_domains'].append('full rooted moustache fibre field')
        for f in ('follicles.md','lip-follicles.npz'):
            r=bind(D/f);b['source_bindings'][r['path']]=r
    b['parent_package554']['authority']=authority
    if groom:
        for f in ['lip-plan.md','curl-trace.jpg','reference-curls.npz']:
            r=bind(D/f);b['source_bindings'][r['path']]=r
    for p in [D/'strategy.md',D/'front-trace-248.jpg',D/'frontal-fit.npz',D/'director.txt']:
        ref=bind(p);b['source_bindings'][ref['path']]=ref
    if lower:
        b['scope']='Lower beard side width and under-chin volume only; both reviewed moustache wings and crown frozen.'
        b['work_unit']['allowed_domains']=['lower beard volume below frontal row 540']
        for f in ['lower-side-plan.md','lower-envelope-297.json','twirlreliefbasegatherfringelocksgrainarcbend567-297-review/independent/receipt.json']:
            a=bind(D/f);b['source_bindings'][a['path']]=a
    b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b)
    return data

with scope():
    state=c.state(TASK)
    same_last=(state['stage']=='EXECUTING' and state['cycle']==298 and lower and source_cycle==273
               and state['brief']['production_contract397']['operations'][0]['recipe']==bind(OUT/f'{slug}-author.json'))
    if state['cycle']>298 or (state['cycle']==298 and not same_last and not (OUT/f'{slug}-c298-dress-run.json').exists()):
        raise ValueError('The current request ends at C298, including technical trials.')
    crown_plan.auth=authority;crown_plan.target=target
    spec=plans(parent,change,slug,reason,[319,323]);b=spec['STRATEGIZING']['brief']
    # Check the actual ordered dependency *before* committing a planning
    # cycle. The planning draft and the native controller must agree.
    from movie_factory import ordered_units555
    with c.connect() as con:
        registered=ordered_units555.registered_package(c.root,con,state)
    if registered and registered[2] and parent!=registered[2][-1]['native']:
        raise ValueError('The edit input must be the most recently cleared native in the ordered package.')
    active_brief=state['brief'] if same_last else b
    if parent not in active_brief['source_bindings'].values():
        raise ValueError('The allowed parent is absent from the admitted source bindings. Replan before reserving a new cycle.')
    if state['direction']['intent']!=target or state['stage']=='EXECUTING' and state['cycle']==source_cycle:
        c.revise(TASK,b,authority,reason,'sikh567-revise-'+slug)
    continuation=source_cycle>=253
    a=D/('lower-side-assignment.json' if lower else 'continuous-locks-assignment.json' if continuous else 'lip-volume-assignment.json' if relief else 'follicle-assignment.json' if follicles else 'twirl-profile-assignment.json' if profile_proof else 'twirl-assignment.json' if groom else 'volume-assignment.json' if volume else 'turn-assignment.json' if polar else 'frontal-assignment.json' if continuation else 'rear-assignment.json')
    rec=[pk.digest(load(step['native_recipe']['path'])) for step in spec['STRATEGIZING']['steps']]
    if not a.exists():
        assignment=dict(node=FAMILY,limit=1 if lower else 7 if continuous else 6 if profile_proof or polar else 12 if continuation else 4,acknowledges_retirement=True,operations=['construction','native_transport','review'],recipes=rec,new_variants=False,renew_automatically=False)
        write(a,dict(decision='approve_governance_exception',task=TASK,human_source=authority,assignment=assignment,scope=reason if groom or polar else 'Registered frontal fit, trim and inspection of its physical garment in all views under the new 50-cycle package.' if continuation else 'Four existing cycles approved for the bounded rear-fold proof including fitting to the frontal trace and restoring the actual materials.'))
    assert load(a)['assignment']['recipes']==rec
    c.governance(TASK,'exception',dict(assignment=load(a)['assignment'],authority=bind(a)),'sikh567-lower-side-volume' if lower else 'sikh567-continuous-locks' if continuous else 'sikh567-referenced-lip-relief' if relief else 'sikh567-image-follicles' if follicles else 'sikh567-exact-profile-twirl' if profile_proof else 'sikh567-exact-twirl' if groom else 'sikh567-exact-volume' if volume else 'sikh567-exact-turn' if polar else 'sikh567-exact-frontal' if continuation else 'sikh567-exact-rear')
    articulate.stages_for=plans;articulate.admit_change=admit;articulate.A=D/'director.txt'
    if groom:
        from runpy import run_path
        admit_groom=run_path(str(D/'groom-admission.py'))['admit_groom']
        articulate.admit_change=lambda:admit_groom(c,TASK,bind,target,bind(D/'moustache-target.jpg'),authority,slug,pk,NEED)
    base_admit=fit.admit;fit.admit=lambda:base_admit(slug)
    articulate.dispatch_stage(parent,change,slug,reason,[319,323])
