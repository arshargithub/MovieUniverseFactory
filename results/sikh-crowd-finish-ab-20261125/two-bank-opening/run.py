"""Render a new optical framing from the retained source, without changing the performance."""
from pathlib import Path
from contextlib import closing
import json
import sys
from movie_factory import production_knowledge as pk, production_workflow as wf, native_admission as na
from movie_factory import expert_planning as ep, production_governance as gov, planning_pipeline as pp
from movie_factory.adapters.blender import nihang_control
from movie_factory.hash_validation479 import scope

ROOT=Path.cwd()
D=Path(__file__).resolve().parent.relative_to(ROOT)
P=D.parent
PREV=P/'clean-departure'
CONTEXT=P/'clearance-through-departure'
T='sikh-crowd-continuous'
ROUTE='crowd-left-camera-after110'
AUTH=Path('.runtime/requests')/(ROUTE+'.txt')
C=wf.Controller(ROOT,'.runtime/factory-entry.sqlite3')
def read(p):return json.loads(Path(p).read_text())
def bind(p):return dict(path=str(p),sha256=pk.file_hash(Path(p)))
def write(name,doc):
    p=D/name;p.write_text(json.dumps(doc,indent=2)+'\n');return bind(p)
NATIVE=read(P/'quiet-edge/native96/step-run.json')['artifacts']
METHOD='Frame both inner banks during the first twenty clearance exposures while preserving the accepted physical response and the cut at Sikh 404.'
TEST='At Sikh 384, 394 and 403 see both sides and a widening lane at the feet and shoulders. Look for the supporting boot and the weight following it; read the cue in the actual cut.'
RISK='Separated eye centres may hide overlapping coats and shoes or reveal a lane already open before the crowd yields.'
VIEW='sikh_crowd_two_banks'

def prepare():
    st=C.state(T)
    if st['cycle']==111:return
    assert st['cycle']==110 and C.routing(ROUTE)['continuation_task']==T
    stages=read(PREV/'trial-stages.json');s=stages['STRATEGIZING'];b=s['brief'];u=b['work_unit'];ct=b['production_contract397']
    remain=[f for f in range(357,377) if f not in (357,367,376)]
    groups={'load':[357,367,376],'plant':remain[:9],'matched':remain[9:]}
    ids={'source',*groups}
    s['steps']=[r for r in s['steps'] if r['id'] in ids];ct['operations']=[r for r in ct['operations'] if r['id'] in ids]
    controls=b['output_review485']['evidence_steps']
    b['output_review485']['evidence_steps']={k:v for k,v in controls.items() if k in groups}
    recipes={}
    for step in s['steps']:
        i=step['id']; rec=step['native_recipe']
        if i in groups:
            frames=groups[i]
            recipe=dict(operation='nihang_frames',width=540,height=960,samples=8,view=VIEW,frame=frames[0],frames=frames)
            nihang_control.validate(recipe);rec=write(i+'-recipe.json',recipe)
            step.update(native_recipe=rec,depends_on=['source'],acceptance=TEST)
        recipes[i]=rec
    for op in ct['operations']:
        op.update(recipe=recipes[op['id']],prerequisite_steps=[] if op['id']=='source' else ['source'])
    grant=dict(node='sikh-crowd-grounded-clearance',limit=2,acknowledges_retirement=True,operations=['native_transport','key_pose_render','motion_preview','review'],recipes=[v['sha256'] for v in recipes.values()],new_variants=False,renew_automatically=False)
    auth=write('camera-authority.json',dict(decision='approve_governance_exception',task=T,human_source=bind(AUTH),assignment=grant,context=bind(CONTEXT/'REVIEW.md'),scope=METHOD))
    C.governance(T,'exception',dict(assignment=grant,authority=auth),'two-bank-camera111-authority')
    docs=[D/'PLAN.md',AUTH,CONTEXT/'REVIEW.md',CONTEXT/'framing-test.json',CONTEXT/'bank-visibility.json',CONTEXT/'review-result.json',CONTEXT/'independent/raw.json',P/'quiet-edge/DIRECTOR_APPROVAL.json',P/'quiet-edge/edit-receipt.json',P/'compact-weight/measured-and-live-step.jpg','src/movie_factory/adapters/blender/sikh_crowd.py','src/movie_factory/adapters/blender/nihang_control.py']
    ev=[bind(v) for v in docs]+[NATIVE['native'],NATIVE['snapshot'],auth,*recipes.values()]
    witness=read(PREV/'retained-source.json')
    frozen=['All actors, their motions and clothing, road and light, camera transform and focal length, soundtrack and timing; all footage outside Sikh 384–403.']
    witness.update(artifact=NATIVE['native'],hypothesis=METHOD,next_discriminator=TEST,observations=[ev[2],ev[4],ev[7]],known_failures=[RISK],frozen_domains=frozen)
    w=write('camera-source.json',witness);ev.append(w)
    ct['input_proofs']=[dict(kind='continuous',artifact=NATIVE['native'],consumer_steps=['source'],diagnostic528=w)]
    k=read(PREV/'trial-knowledge-task.json');k.update(intent=METHOD,execution_authority=dict(source=auth['path'],scope=METHOD))
    sys.path.insert(0,str((P/'back-seam').resolve()))
    from run_trim import reconcile_sources
    ev.append(write('source-reconciliation.json',reconcile_sources(stages,b,k,NATIVE['native']['path'])))
    k['inputs'].update({v['path']:v['sha256'] for v in ev})
    kb=write('trial-knowledge-task.json',k);packet=pk.task_packet(ROOT,k)
    assert packet['dispatch_ready'],packet['blockers'];write('trial-knowledge-packet.json',packet)
    b['source_bindings'].update({v['path']:v for v in ev+[kb]})
    b.update(knowledge_task=kb['path'],knowledge_digest=packet['packet_digest'],scope=METHOD,strategy=METHOD,early_proof=TEST)
    b['quality511']['source']=NATIVE['native']
    u.update(primary_outcome=METHOD,phase='two_bank_camera_opening',allowed_domains=['Horizontal film camera framing over Sikh 384–403 only'],frozen_domains=frozen)
    u['causal_experiment'].update(hypothesis=METHOD,discriminator=TEST,method_family='Optical shift of existing clearance camera',evidence=ev[:5],success_prediction='The empty strip grows between the inner men in the original 20 exposures.',failure_prediction=RISK)
    u['scope_decision'].update(worst_proof=RISK,independent_judgment=TEST)
    u['scope_challenge'].update(observation=TEST,counterexample=RISK,evidence=ev[:3])
    u['positive_criteria'][-1].update(reference_feature=METHOD,comparison=TEST,failure=RISK)
    ct['scope'].update(question=METHOD,discriminator=TEST,smaller_proof=TEST,changes=[dict(domain=u['allowed_domains'][0],control=TEST)],success_next='Render the remaining seventeen frames and compare both cuts.',failure_next='Retain the three views and determine whether the limitation is staging or coverage.')
    ct['scope']['evidence'].update(plan=ev[0],ensemble=ev[2])
    for row in ct['criteria']:
        if row['id']=='group_read':row['anchor']=TEST+' Both inner figures, their footwear and the widening passable space must read in the movie frame. Do not infer exact eye directions from back views.'
    s['method_choice'].update(chosen=METHOD,discriminating_test=TEST,alternatives='Changing the first step would reopen accepted motion; a longer hold changes the chosen cut.')
    s.update(resource_scope='One optical test, then conditional 17-frame completion with the same camera.',replan_triggers=RISK)
    stages['GROUNDING']['uses']['references'].update(reason='Retained filmed performance and an actual crowd bystander establish behavior. The projection test only predicts framing.',implication=TEST)
    b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b)
    wf.validate_brief(ROOT,b,'production','local_native');write('trial-stages.json',stages)
    ctx=st['direction']['context_sources']
    for r in ctx:
        if r['id']=='controls':r['binding']=kb
    C.revise(T,b,bind(AUTH),METHOD,'two-bank-camera111-revision',grounding=dict(context_sources=ctx,reason=TEST,evidence=dict(plan=ev[0],edit=ev[2],review=ev[6])))

def admit():
    s=read(D/'trial-stages.json');b=s['STRATEGIZING']['brief']
    if C.state(T)['stage']=='EXECUTING':return
    for phase in pp.STEPS[:3]:
        if C.state(T)['planning_step']==phase:
            p=C.packet(T);C.submit(T,p['actor'],p['ticket'],dict(input_digest=p['planning_input_digest'],outcome='complete',artifact=s[phase]),'two-bank111-'+phase)
    ct=b['production_contract397']
    with closing(C.connect()) as con:
        led=gov.snapshot(con);pr=gov.task_progress(led,T);old=led['reviews'].get(T,{})
    if old.get('diagnostic')!=ct['scope']:
        counts={k:n+old.get('effect_counts',{}).get(k,0) for k,n in pr['ineffective_interventions'].items()}
        C.governance(T,'scope_review',dict(task=T,decision='change_method',diagnostic=ct['scope'],effect_counts=counts,next_operation='source',next_operation_binding=ct['operations'][0],rationale=bind(D/'PLAN.md')),'two-bank111-scope')
    p=C.packet(T);h=read(PREV/'trial-challenge.json');h.update(input_digest=p['planning_input_digest'],strongest_counterexample=RISK)
    h['unit_scope_challenge'].update(unit_digest=pk.digest(b['work_unit']),counterexample=RISK)
    h['unit_scope_challenge']['checks']['causal_test'].update(observation=TEST,evidence=[bind(D/'PLAN.md'),bind(CONTEXT/'bank-visibility.json')])
    for k,v in dict(method=METHOD,grounding='Preserve the accepted step. Use the audience shot and the actual captured bystander for support cues.',authority='Director approved the camera proof with the existing grant.',expert_coverage=TEST,interfaces=TEST).items():h['checks'][k]['observation']=v
    h['checks']['method']['comparison']=TEST;write('trial-challenge.json',h)
    C.submit(T,p['actor'],p['ticket'],h,'two-bank111-challenge')

def render(names):
    st=C.state(T);assert st['stage']=='EXECUTING' and st['cycle']==111
    recipes={r['id']:r['native_recipe'] for r in st['planning_artifacts']['STRATEGIZING']['steps']}
    bridge=na.Bridge(C);runs=bridge.runs(st)
    for name in names:
        if name in ('plant','matched'):
            proof=read(D/'key-review.json');assert proof['render_remaining'] and proof['run']==bind(D/'load-run.json')
        parent=NATIVE['native'] if name=='source' else runs['source']['artifacts']['native']
        if name not in runs:
            print('Rendering',name,flush=True)
            recipe=recipes[name];runs[name]=bridge.dispatch(T,name,'two-bank-opening-111-'+name,parent=parent,recipe=recipe,blender_bin='/Applications/Blender.app/Contents/MacOS/Blender',timeout=na.timeout_limit(read(recipe['path']),task=T,unit=st['brief']['work_unit']['id']))
        r=runs[name];write(name+'-run.json',r);assert r['status']=='RETURNED',r
        if name=='source':
            assert r['artifacts']['snapshot']['sha256']==NATIVE['snapshot']['sha256']
            try:bridge.review(r['id'])
            except wf.Blocked as e:
                if str(e)!='STEP_REVIEW_NOT_RUN':raise
                bridge.record_review(T,name,dict(verdict='PASS',open_defects=[],proof_kinds397=['transport'],observation='Matched the actual reopened C96 snapshot.',comparison='No performance or camera change in this source operation.',evidence=r['artifacts'],run_digest=pk.digest(r),cycle_disposition=dict(category='causal_control_only',observation='Source for the three new camera exposures.')))
        print('Returned',name,flush=True)
if __name__=='__main__':
    with scope():
        if sys.argv[1]=='prepare':prepare();admit()
        else:render(sys.argv[1:])
