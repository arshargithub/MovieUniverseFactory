from lower import *
from movie_factory import ordered_units555
slug=sys.argv[1] if len(sys.argv)>1 else 'frontalcloth568'
registered=slug=='registeredturns568'
five_view=slug=='wovenarc568'
slope=slug=='napeslope568'
sewn=slug=='sewnturn568'
ownership=slug=='lapcontrol568'
facing=slug=="hemfacing568"
pigment=slug=="meridians568"
side=slug=="sidehem568"
contact=slug=="skinseat568"
cycle=309 if contact else 308 if side else 307 if pigment else 306 if facing else 305 if ownership else 304 if sewn else 303 if slope else 302 if five_view else 301 if registered else 300
parent=load(OUT/'twirlreliefbasegatherfringelocksgrainarcbendround567-c299-dress-run.json')['artifacts']['native']
if ownership:parent=load(OUT/'sewnturn568-c304-dress-run.json')['artifacts']['native']
if facing:parent=load(OUT/'lapcontrol568-c305-dress-run.json')['artifacts']['native']
if pigment:parent=load(OUT/'hemfacing568-c306-dress-run.json')['artifacts']['native']
if side:parent=load(OUT/'meridians568-c307-dress-run.json')['artifacts']['native']
if contact:parent=load(OUT/'sidehem568-c308-dress-run.json')['artifacts']['native']
target='Match the angular frontal winding, substantial crown and natural cloth relief of the reference. At the upper right the folded turns have slender terminations, and the diagonal on the left is continuous.'
reason=(D/'crown_findings.md').read_text()
if registered:
    reason+=' The C300 critic found the upper-right ends still broad and a branching crease on the left. Use per-height frontal outline controls, a local colour residual and upper-rear compression. Supply an uncropped true side and rear.'
if five_view:
    reason+=' The C301 critic found lumpy upper-rear silhouette, crowded rear winding, frontal transverse kink and thick forehead hem. Fit the front and hero masks with localized sectional constraints and use the actual side and rear studies for fabric colour and course continuity.'
if slope:
    reason+=' The current reference-aligned upper silhouette is credible, but the lower rear of the hero view ends inside its traced boundary. Extend the local side and depth together, join the hanging panel root, and match the frontal and rear diffuse courses to actual artwork.'
if sewn:
    reason+=' The C303 hero lower-rear edge error improved from 39 to 2 pixels, but the correction pushed the rim outward above that region. Solve frontal and oblique boundaries together, and use depth-tested atlas sampling, smoother geometry and shallow relief along the actual cloth.'
if ownership:
    reason+=' The measured hero outline now stays within 3 px across the rear slope. Identify the owner of the lateral discontinuity using native meshes and a matched single-layer visibility control, then inspect the back lower edge for gaps.'
if facing:
    reason+=" C305 identified the stale temple facing as the source of a dark detached edge behind the ear. Rebuild its outer rim against the actual evaluated current hem and its underside against the skull; verify in frontal, hero, reverse and wearing views."
if pigment:
    reason+=" The lining now follows every fitted hem sample. Compare native reflectance and reference at each observed meridian and transfer the colour residual to the single dye map. Check left crossover, top gathered ends, lower frontal fold contrast and high rear."
if side:
    reason+=" Comparing actual true-side cloth against the nose-registered study reveals that the lower arc descends ahead of the ear by up to roughly 90 px, while the frontal lower tips have independent errors. Refit the asymmetric worn edge in depth and height in a common 3D solve. Carry its actual lining and tied root along. Check rearward fullness and frontal silhouette separately."
if contact:
    reason+=" The true-side slope reaches the ear and nape, but frontal inspection exposes skin through the right lower cloth. Use the actual evaluated skull depth, a frontal brow hold and traced tapered hem landmarks. Fold the return upward into the cloth. Verify forehead, ear and both tips before recolouring."
def plan(*args):
    spec=prior.stages(*args);b=spec['STRATEGIZING']['brief']
    b.update(intent=target,audience_result=target,scope='Frontal indigo cloth relief and pigment, preserving forehead seating and identity.')
    b['requirements'][0]['criterion']=target
    b['work_unit'].update(primary_outcome=target,allowed_domains=['exposed indigo frontal surface relief and corresponding cloth colour'])
    b['work_unit']['positive_criteria'][0].update(reference_feature=target,failure='Stepped bulges at upper right, floating crest, ragged dark left crossover, flattened folds or a raised brow edge.')
    b['production_contract397']['criteria'][0]['anchor']=target
    b['quality511']['evidence_conditions'][CRIT]['source'][0]['subject']=target
    b['learning_transfer517']['derivations'][0].update(observable_target=target,mechanism=reason,failure_probe='Dark art and surface shading can line up into a spurious gouge on the viewer-left crossover.')
    b['parent_package554']['authority']=auth
    if contact:
        for r in (bind(D/"skin-seat.npz"),bind(D/"skin_seat.py"),bind(D/"phone-test-308.jpg")): b["source_bindings"][r["path"]]=r
    if side:
        for r in (bind(D/"side-hem.npz"),bind(D/"side_hem.py"),bind(D/"c307-surface/independent/receipt.json")): b["source_bindings"][r["path"]]=r
    if pigment:
        for r in (bind(D/"registered-meridians.png"),bind(D/"meridians.py")): b["source_bindings"][r["path"]]=r
    if facing:
        for r in (bind(D/"selvage-rear.jpg"),bind(D/"lap-left.jpg")): b["source_bindings"][r["path"]]=r
    if sewn:
        for r in (bind(D/'sewn-turns.npz'),bind(D/'sewn-indigo.png'),bind(D/'hero-bound-303.jpg'),bind(D/'hero-edge-303.json')):
            b['source_bindings'][r['path']]=r
    if slope:
        for r in (bind(D/'slope-turns.npz'),bind(D/'slope-indigo.png'),bind(D/'hero-bound-302.jpg')):
            b['source_bindings'][r['path']]=r
    if five_view:
        for r in (bind(D/'five-view-turns.npz'),bind(D/'five-view-indigo.png'),bind(D/'c301-surface/independent/receipt.json')):
            b['source_bindings'][r['path']]=r
    if registered:
        for r in (bind(D/'registered-turns.npz'),bind(D/'registered-indigo.png'),bind(D/'c300-surface/independent/raw.json')): b['source_bindings'][r['path']]=r
    for r in (auth,parent,bind(D/'crown_findings.md'),bind(D/'diagnostic-wrap.jpg'),bind(D/'frontal-wrap.npz'),bind(D/'frontal-indigo.png')):
        b['source_bindings'][r['path']]=r
    b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b)
    return spec
with scope():
    crown_plan.auth=auth;crown_plan.target=target
    if 'profile' not in crown_plan.views:crown_plan.views.insert(4,'profile')
    state=c.state(TASK)
    with c.connect() as con: _,_,clears=ordered_units555.chain(ROOT,con,state)
    if any(x['unit']=='crown' for x in clears):
        ordered_units555.reopen(c,TASK,'crown',bind(D/'crown_findings.md'),'sikh568-frontal-surface-reopen')
    spec=plan(parent,prior.change,slug,reason,[319,323]);brief=spec['STRATEGIZING']['brief']
    if state['cycle']==cycle-1:c.revise(TASK,brief,auth,reason,slug+'-brief')
    assert c.state(TASK)['cycle']==cycle
    assignment=dict(node=FAMILY,limit=1,acknowledges_retirement=True,operations=['construction','native_transport','review'],recipes=[pk.digest(load(x['native_recipe']['path'])) for x in spec['STRATEGIZING']['steps']],new_variants=False,renew_automatically=False)
    f=D/(slug+'-assignment.json');write(f,dict(decision='approve_governance_exception',task=TASK,human_source=auth,assignment=assignment,scope=reason))
    c.governance(TASK,'exception',dict(assignment=assignment,authority=bind(f)),slug+'-proof')
    articulate.stages_for=plan;articulate.A=D/'director.txt';articulate.admit_change=crown_plan.admit
    original=fit.admit;fit.admit=lambda:original(slug+'-admission')
    articulate.dispatch_stage(parent,prior.change,slug,reason,[319,323])
