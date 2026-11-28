from order import *
import articulate
from articulate import *
from measure_dress import close
import argparse
a=argparse.ArgumentParser();a.add_argument('phase');a.add_argument('slug');a.add_argument('parent');a.add_argument('--extra',default='323');a.add_argument('--inspect-after');a.add_argument('--essential-views',action='store_true');a.add_argument('--close',nargs=3)
ns=a.parse_args();ps,pc=ns.parent.split(':')
parent=load(OUT/f'{ps}-c{pc}-dress-run.json')['artifacts']['native']
spec=load(definition)
unit=next(u for u in spec['units'] if pk.digest(dict(operation='nihang_patch',frame=310,**rh.PROFILE,edits=[edit(ns.phase)])) in u['edit_recipes'])
reason=unit['target']
extras=[int(v) for v in ns.extra.split(',') if v]
orig=articulate.stages_for
def stages(*args):
    plan=orig(*args);b=plan['STRATEGIZING']['brief']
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
        names={'dress','profile','front','left','right','reveal','sideburn-under-wrap','sideburn-worn'}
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
        names.update(rh.CHECK_VIEWS[f][0] for f in (349,350,351,352,353) if f in extras)
        strat=plan['STRATEGIZING'];strat['steps']=[s for s in strat['steps'] if s['id'] in names]
        contract=b['production_contract397']
        contract['operations']=[r for r in contract['operations'] if r['id'] in names]
        table=b['output_review485']['evidence_steps']
        b['output_review485']['evidence_steps']={k:v for k,v in table.items() if k in names}
        fids=[load(s['native_recipe']['path'])['frame'] for s in strat['steps'] if s['id']!='dress']
        b['work_unit']['appearance_proof']['poses']=fids
        b['quality511']['evidence_conditions'][CRIT]['source']=[dict(subject='Released cotton and its right ear attachment',frame=f,view=rh.VIEW,engine='CYCLES',width=768,height=768,samples=16) for f in fids]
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
    if ns.inspect_after and name.endswith('-'+ns.inspect_after+'-run.json') and value['status']=='RETURNED':
        print('Registered inspection frame is ready.',flush=True)
        raise SystemExit(0)
    return result
articulate.save=save_observation
with scope():
    st=c.state(TASK)
    if ns.close:close(ns.close[0],int(ns.close[1]),ns.close[2])
    articulate.dispatch_stage(parent,edit(ns.phase),ns.slug,reason,extras)
