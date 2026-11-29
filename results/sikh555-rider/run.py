from order import *
import articulate
from articulate import *
from measure_dress import close
import argparse
a=argparse.ArgumentParser();a.add_argument('phase');a.add_argument('slug');a.add_argument('parent');a.add_argument('--extra',default='323');a.add_argument('--inspect-after');a.add_argument('--essential-views',action='store_true');a.add_argument('--close',nargs=3)
ns=a.parse_args();ps,pc=ns.parent.split(':')
previous_recipe=OUT/f'{ns.slug}-author.json'
if previous_recipe.exists() and load(previous_recipe)!=dict(operation='nihang_patch',edits=[edit(ns.phase)],frame=310,**rh.PROFILE):
    raise ValueError('This attempt name already belongs to another native edit')
parent=load(OUT/f'{ps}-c{pc}-dress-run.json')['artifacts']['native']
spec=load(definition)
unit=next(u for u in spec['units'] if pk.digest(dict(operation='nihang_patch',frame=310,**rh.PROFILE,edits=[edit(ns.phase)])) in u['edit_recipes'])
reason=unit['target']
extras=[int(v) for v in ns.extra.split(',') if v]
orig=articulate.stages_for
def stages(*args):
    plan=orig(*args);b=plan['STRATEGIZING']['brief']
    if ns.slug=='originalfit150':
        original=load(OUT/'cheek-c21-dress-run.json')['artifacts']['native']
        b['source_bindings'][original['path']]=original
    # Carry the live Director allocation into each unit when a parent grant
    # has already been extended. Artistic and governance caps still apply.
    b['work_unit']['cycle_window'][1]=c.state(TASK)['max_corrections']
    b['parent_package554']=dict(outcomes=[u['name'] for u in spec['units']],authority=bind(D5/'director.txt'))
    b['micro_unit555']=dict(definition=bind(definition),unit=unit['name'])
    b['work_unit']['primary_outcome']=reason
    b['work_unit']['positive_criteria'][0]['reference_feature']=reason
    b['production_contract397']['criteria'][0]['anchor']=reason
    b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b)
    if unit['name']=='beard':
        rank={k:i for i,k in enumerate(('dress','auricle-albedo','auricle-original-clay','auricle-clay','sideburn-under-wrap','sideburn-exposed','profile','front','left','right','reveal','rear-oblique','rear'))}
        plan['STRATEGIZING']['steps'].sort(key=lambda step:rank.get(step['id'],99))
    elif unit['name']=='shoulder':
        rank={k:i for i,k in enumerate(('dress','root-cutaway','shoulder-released','root-detail','root-anatomy','shoulder-rear','shoulder-profile','front','reveal','left','right','profile','rear','rear-oblique'))}
        plan['STRATEGIZING']['steps'].sort(key=lambda step:rank.get(step['id'],99))
    if unit['name']=='beard' and ns.essential_views:
        b['intent']=('Fit the exposed beard and moustache of the recurring Sikh rider. Use the original portrait and the true side construction view. The beard must have a broad, naturally waved fall beneath the jaw in profile and from the front. The lower edge has body toward the throat, instead of ending in a thin point. Preserve a readable chin, lip-rooted moustache, ear boundary and the Director’s restraint on forward projection and busy outer hair. Review the exposed face in the intended and revealing cameras.')
        names={'dress','profile','front','left','right','reveal','sideburn-under-wrap','sideburn-worn'}
        if {330,371,372}<=set(extras):
            names.update(('ear-bare','source-oblique-bare','source-oblique-worn'))
            b['intent']+=' Inspect the ear in the actual fitted camera against its original portrait, including the rim height, lobe and adjacent sideburn. Preserve the broad beard and moustache.'
        if 373 in extras:
            names.add('source-oblique-sideburn')
            b['intent']+=' The worn image establishes the visible lobe and cloth edge. A co-registered local cutaway establishes the underlying helix, ear height and hair clearance through that same camera.'
        if {374,375}<=set(extras):
            names.update(('nasal-clay','nasal-pigment'))
            b['intent']+=' Isolate the true nasal surface and its diffuse colour in the original camera before correcting the far wall.'
            order=['dress','nasal-clay','nasal-pigment']
            plan['STRATEGIZING']['steps'].sort(key=lambda step:order.index(step['id']) if step['id'] in order else 99)
        if {376,377,378,379}<=set(extras):
            names.update(('source-front-bare','front-pigment','front-clay','source-front-worn'))
            b['intent']+=' Compare the nose base in both original fitting cameras. Inspect the nostril openings, columella and lip transition in the worn portrait; use the material-isolation views to identify the cause of any defect.'
            priority=('dress','source-front-bare','front-pigment','front-clay','source-front-worn','nasal-clay','nasal-pigment')
            plan['STRATEGIZING']['steps'].sort(key=lambda step:priority.index(step['id']) if step['id'] in priority else 99)
        if set(rh.NASAL_TARGETS)<=set(extras):
            priority=['dress']+[rh.CHECK_VIEWS[f][0] for f in rh.NASAL_TARGETS]
            names.update(priority)
            plan['STRATEGIZING']['steps'].sort(key=lambda step:priority.index(step['id']) if step['id'] in priority else 99)
            b['intent']+=' Measure the colour response of the fitted skin to the actual portrait lights in both solved reference cameras.'
        if 353 in extras:
            names.add('low-frontal-worn')
            b['intent']+=' Inspect the nasal sill and columella in the low camera and in normal reveal light. Preserve the rider’s identity, beard, lip and ear attachments. A local nasal repair must give a credible result in both original fitting views.'
        strat=plan['STRATEGIZING'];strat['steps']=[step for step in strat['steps'] if step['id'] in names]
        contract=b['production_contract397'];contract['operations']=[op for op in contract['operations'] if op['id'] in names]
        views=b['output_review485']['evidence_steps'];b['output_review485']['evidence_steps']={k:v for k,v in views.items() if k in names}
        fs=[load(step['native_recipe']['path'])['frame'] for step in strat['steps'] if step['id']!='dress']
        b['work_unit']['appearance_proof']['poses']=fs
        b['quality511']['evidence_conditions'][CRIT]['source']=[dict(subject='Exposed facial groom and sideburn roots',frame=f,view=rh.VIEW,engine='CYCLES',width=768,height=768,samples=16) for f in fs]
        b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b)
    compact=unit['name']=='shoulder' and {345,347,348}<=set(extras) and 342 not in extras
    if compact:
        # The exact native is re-opened for every retained view. Four cameras
        # already cover the sides, face and back, and the paired wide inspection
        # exposes the otherwise concealed attachment on the same sightline.
        b['intent']=('Fit the rear free end of the recurring rider’s turban while he is wearing it, over the exact cleared face and facial groom. '
            'Show the real exit behind his right ear in the pre-existing wrap and the complete hanging fabric on the right shoulder. '
            'Check the face and the full headwrap at the wearing angles. The local cutaway identifies the real connection and the ear as a landmark. '
            'The standalone bareheaded portrait is outside this wardrobe unit. A change to the face or an anatomical defect observable in the worn costume remains in scope.')
        names={'dress','shoulder-released','root-cutaway','shoulder-rear','reveal','rear','full-ear-drape','full-ear-inspection'}
        if 367 in extras:
            names.update(('profile','profile-components'))
            b['intent']+=' Inspect the full left profile, along the lower turban edge, ear, jaw and fitting collar. Compare an exact component view to identify the beard boundary.'
        if {371,372}<=set(extras):
            names.update(('source-oblique-bare','source-oblique-worn'))
            b['intent']+=' Compare the actual ear, eye and nose heights to the oblique facial study from its original solved camera, then inspect the same ear in the low wearing camera.'
        if 373 in extras:
            names.add('source-oblique-sideburn')
            b['intent']+=' Use the registered cotton cutaway and opaque wearing image together for the concealed ear-to-sideburn interface and the visible dressed silhouette.'
        names.update(rh.CHECK_VIEWS[f][0] for f in (349,350,351,352,353,360,361,362,363) if f in extras)
        if 354 in extras:
            names.add('sideburn-under-wrap')
            b['intent']+=' Register the actual right pinna and the traced selvage in the same inspection camera; compare the worn and exposed nose with the solved facial study.'
        if 366 in extras:
            names.add('released-weave')
            b['intent']+=' Inspect the woven surface both over the shoulder and through a close camera. The indigo material must still belong to the same headwrap.'
        if set(range(374,380))<=set(extras):
            names.update(rh.CHECK_VIEWS[f][0] for f in range(374,380))
            b['intent']+=' Inspect the exposed face in the two original fitting cameras; use the original front and oblique studies to check the nasal base and eye lines and the cleared native to check wardrobe continuity.'
        strat=plan['STRATEGIZING'];strat['steps']=[s for s in strat['steps'] if s['id'] in names]
        contract=b['production_contract397']
        contract['operations']=[r for r in contract['operations'] if r['id'] in names]
        table=b['output_review485']['evidence_steps']
        b['output_review485']['evidence_steps']={k:v for k,v in table.items() if k in names}
        fids=[load(s['native_recipe']['path'])['frame'] for s in strat['steps'] if s['id']!='dress']
        b['work_unit']['appearance_proof']['poses']=fids
        b['quality511']['evidence_conditions'][CRIT]['source']=[dict(subject='Released cotton and its right ear attachment',frame=f,view=rh.VIEW,engine='CYCLES',width=768,height=768,samples=16) for f in fids]
        b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b)
        if ns.slug=='innercourse':
            priority=['dress','pinna-worn-worst','pinna-bare-control','low-frontal-worn','root-cutaway']
            strat['steps'].sort(key=lambda step:priority.index(step['id']) if step['id'] in priority else 99)
        if 366 in extras:
            priority=['dress','released-weave','shoulder-released']
            strat['steps'].sort(key=lambda step:priority.index(step['id']) if step['id'] in priority else 99)
    if unit['name']=='cover':
        names=['dress','face-frontal','ear-covered','ear-cutaway','shoulder-covered','shoulder-released','covered','reveal','released-tail','covered-tail','rear']
        if {330,364,365}<=set(extras):
            names[1:1]=['ear-terminal','ear-bare','cotton-macro','profile']
        if {367,369,370}<=set(extras):
            names[1:1]=['continuous-tuck','covered-opposite','profile-components']
        strat=plan['STRATEGIZING'];strat['steps']=sorted([s for s in strat['steps'] if s['id'] in names],key=lambda s:names.index(s['id']))
        assert {s['id'] for s in strat['steps']}==set(names)
        b['production_contract397']['operations']=[op for op in b['production_contract397']['operations'] if op['id'] in names]
        table=b['output_review485']['evidence_steps'];b['output_review485']['evidence_steps']={k:v for k,v in table.items() if k in names}
        fs=[load(s['native_recipe']['path'])['frame'] for s in strat['steps'] if s['id']!='dress']
        b['work_unit']['appearance_proof']['poses']=fs
        entities=['Sikh rider head','facial groom','released turban end','crown skin','covered turban end']
        b['quality511']['regions']=[dict(id=k,mode='mutable' if k==entities[-1] else 'frozen',entities=[k],criteria=[CRIT],selectors={k:[k]}) for k in entities]
        b['quality511']['dependencies']=[[entities[-1],k] for k in entities[:-1]]
        b['quality511']['evidence_conditions'][CRIT]['source']=[dict(subject='Rider in both static cotton fits, including the opposite ear',frame=f,view=rh.VIEW,engine='CYCLES',width=768,height=768,samples=16) for f in fs]
        b['intent']=('Dress the same rider using the material in the cleared shoulder drape. Carry the free end over his lower face and tuck its corner above his left ear. '
                     'Check both wearing states, eye clearance, any hair breaking through, the actual tuck and the cotton grain. Evaluate static wearing only.')
        b['work_unit']['allowed_domains']=['covered configuration of the existing cotton panel']
        b['learning_transfer517']['derivations'][0].update(influence_regions=['nose bridge and eyes','both cheek edges','lower beard','far ear','crown wraps','shoulder drape'],
            observable_target=unit['target'],mechanism='Compare both native endpoints. Measure matched warp and weft, inspect the full face and reveal the tucked corner behind the far crown.',
            failure_probe='A narrow mask leaves the jaw uncovered, a hovering end fails the tuck, or a stretched independent strip impersonates the same free end.')
        model_ref=bind('.runtime/art-direction/series01-sikh256/references/IMG_0260.jpeg')
        b['source_bindings'][model_ref['path']]=model_ref
        if 364 in extras:
            groom_ref=upstream_groom_profile()
            b['source_bindings'][groom_ref['path']]=groom_ref
            b['intent']+=' Compare the exposed groom in true profile with the face study and the original art. Look for a broad dark fall under the chin, natural waves and restrained projection. Establish the tuck location relative to the actual ear and compare the same yarn lengths in both fits.'
        b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b)
    return plan
articulate.stages_for=stages;articulate.A=D5/'director.txt'
# Stop an iteration after its first revealing render when a measured defect
# already excludes it. Keep the admitted render and original evidence.
original_save=articulate.save
def save_observation(name,value):
    result=original_save(name,value)
    if unit['name']=='shoulder' and name.endswith('-shoulder-released-run.json') and value['status']=='RETURNED':
        from panel_checks import crossings
        import numpy as np
        proof=load(Path(value['parent']['path']).parent/'patch-evidence.json')
        p=np.asarray(proof['cloth_controls']['Uncovered']).reshape(78,11,3)
        hits=crossings(p)[0]
        if any(proof['released_collisions'].values()) or len(hits):
            raise SystemExit('Visible trial retained. Cloth intersections require correction.')
    if ns.inspect_after and value.get('step')==ns.inspect_after and name.endswith('-run.json') and value['status']=='RETURNED':
        print('Registered inspection frame is ready.',flush=True)
        raise SystemExit(0)
    return result
articulate.save=save_observation
with scope():
    st=c.state(TASK)
    if ns.close:close(ns.close[0],int(ns.close[1]),ns.close[2])
    articulate.dispatch_stage(parent,edit(ns.phase),ns.slug,reason,extras)
