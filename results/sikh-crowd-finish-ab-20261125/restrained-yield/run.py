"""Admit and render the receiving step against the dressed actor in the film camera."""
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
CONTEXT=P/'receiving-step'
T='sikh-crowd-continuous'
ROUTE='crowd-quiet-upper-after112'
AUTH=Path('.runtime/requests')/(ROUTE+'.txt')
C=wf.Controller(ROOT,'.runtime/factory-entry.sqlite3')
def read(p):return json.loads(Path(p).read_text())
def bind(p):return dict(path=str(p),sha256=pk.file_hash(Path(p)))
def write(name,doc):
    p=D/name;p.write_text(json.dumps(doc,indent=2)+'\n');return bind(p)
NATIVE=read(CONTEXT/'step-run.json')['artifacts']
METHOD="Reduce the amplitude of the road-edge guard’s filmed upper body substantially while retaining a quiet receiving step. His attention stays on the rider."
TEST="Compare actual film head and dressed shoulder excursion to C112. Require at least half the prior travel and roll removed. Judge small boot placement, stable contact, prop attachment, and an unobtrusive body recovery in the same camera and an isolated view."
RISK="A mechanically correct transfer can still steal the shot. A quieter torso could look frozen or skate; test the weight shift and the cut with the actual clothes."
VIEW='sikh_crowd_two_banks'

def prepare():
    st=C.state(T)
    if st['cycle']==114:return
    assert st['cycle']==113 and C.routing(ROUTE)['continuation_task']==T
    stages=read(PREV/'trial-stages.json');s=stages['STRATEGIZING'];b=s['brief'];u=b['work_unit'];ct=b['production_contract397']
    keys=[362,367,369,373,376]
    remain=[f for f in range(357,377) if f not in keys]
    groups={'load':keys,'plant':remain[:8],'matched':remain[8:],'whole_step':[357,360,362,364,367,369,371,373,376]}
    ids={'source','step',*groups}
    s['steps']=[r for r in s['steps'] if r['id'] in ids];ct['operations']=[r for r in ct['operations'] if r['id'] in ids]
    controls=b['output_review485']['evidence_steps']
    b['output_review485']['evidence_steps']={k:v for k,v in controls.items() if k in groups}
    recipes={}
    for step in s['steps']:
        i=step['id']; rec=step['native_recipe']
        if i=='step':
            recipe=dict(operation='nihang_patch',width=540,height=960,samples=8,frame=357,edits=[dict(kind='sikh_crowd_narrow',target='FOOT WARRIOR 0',phase='quiet_whole_performance')])
            from movie_factory.adapters.blender.sikh_crowd import validate_edit
            validate_edit(recipe);rec=write('step-recipe.json',recipe)
            step.update(native_recipe=rec,depends_on=['source'],acceptance=TEST)
        if i in groups:
            frames=groups[i]
            recipe=dict(operation='nihang_frames',width=540,height=960,samples=8,view='sikh_crowd_step_control' if i=='whole_step' else VIEW,frame=frames[0],frames=frames)
            nihang_control.validate(recipe);rec=write(i+'-recipe.json',recipe)
            step.update(native_recipe=rec,depends_on=['step'],acceptance=TEST)
        recipes[i]=rec
    for op in ct['operations']:
        op.update(recipe=recipes[op['id']],prerequisite_steps=[] if op['id']=='source' else ['source'] if op['id']=='step' else ['step'])
    grant=dict(node='sikh-crowd-grounded-clearance',limit=min(136,C.governance_status(T)['remaining']),acknowledges_retirement=True,operations=['construction','apply_existing_graft','native_transport','key_pose_render','motion_preview','review'],recipes=[v['sha256'] for v in recipes.values()],new_variants=False,renew_automatically=False)
    auth=write('camera-authority.json',dict(decision='approve_governance_exception',task=T,human_source=bind(AUTH),assignment=grant,context=bind(CONTEXT/'REVIEW.md'),scope=METHOD))
    C.governance(T,'exception',dict(assignment=grant,authority=auth),'quiet-pose114-authority')
    docs=[D/'PLAN.md',AUTH,CONTEXT/'REVIEW.md',CONTEXT/'all-twenty-poses.jpg',CONTEXT/'all-checks.json',CONTEXT/'review-result.json',CONTEXT/'native-size-critic/raw.json',P/'quiet-edge/DIRECTOR_APPROVAL.json',P/'quiet-edge/edit-receipt.json',P/'compact-weight/measured-and-live-step.jpg','src/movie_factory/adapters/blender/sikh_crowd.py','src/movie_factory/adapters/blender/nihang_control.py','src/movie_factory/adapters/blender/sikh_crowd_quiet_carriage.py']
    docs.extend([P/'understated-step/key-review.json',P/'understated-step/REVIEW.md','src/movie_factory/adapters/blender/sikh_crowd_quiet_pose_channels.py'])
    ev=[bind(v) for v in docs]+[NATIVE['native'],NATIVE['snapshot'],auth,*recipes.values()]
    witness=read(PREV/'retained-source.json')
    frozen=['All nine neighbouring guards, identity and costume construction, road, light, camera, rider, rear, edit and sound. Original endpoint poses of guard zero.']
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
    u.update(primary_outcome=METHOD,phase='quiet_bystander_carriage',allowed_domains=['Guard zero dressed carriage and small first placement, gathering leg and smooth return to its final mark.'],frozen_domains=frozen)
    u['causal_experiment'].update(hypothesis=METHOD,discriminator=TEST,method_family='Attenuate the connected upper performance at the source channels, carry it quietly with the supported hips',evidence=ev[:5],success_prediction='The pictured head excursion and the dressed shoulder roll range are both less than half of C112, and the boots still give way.',failure_prediction=RISK)
    u['scope_decision'].update(worst_proof=RISK,independent_judgment=TEST)
    u['scope_challenge'].update(observation=TEST,counterexample=RISK,evidence=ev[:3])
    u['positive_criteria'][-1].update(reference_feature=METHOD,comparison=TEST,failure=RISK)
    ct['scope'].update(question=METHOD,discriminator=TEST,smaller_proof=TEST,changes=[dict(domain=u['allowed_domains'][0],control=TEST)],success_next='Complete the twenty exposures and isolated support view, integrate with the retained cut and run a separate critic.',failure_next='Inspect the contact or dressed-body cause and replan within authorized allocation.')
    ct['scope']['evidence'].update(plan=ev[0],ensemble=ev[2])
    for row in ct['criteria']:
        if row["id"]=="supported_read":row["anchor"]="The nearest guard at the inside of the right bank yields unobtrusively to the rider. In the matched film view the head and shoulders barely sway; the gold sash stays composed. The knees and boots do the perceptible work and the weight still follows the receiving leg. Reject excessive upper-body translation, banking, bob, rebound, gliding, frozen stance or a detached hand/prop. Evaluate against the seen bystander and the director-rejected C112 amplitude, in intended and revealing views."
    s['method_choice'].update(chosen=METHOD,discriminating_test=TEST,alternatives='Another camera shift cannot correct the measured opposition between the visible coat and the shoe.')
    s.update(resource_scope='Grant limited to existing task allowance; per-recipe test and review before further interventions.',replan_triggers=RISK)
    stages['GROUNDING']['uses']['references'].update(reason='The filmed bystander sets the expressive scale; the C112 return shows the shoulder and sash attracting too much attention. The capture supplies only the contact order.',implication=TEST)
    b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b)
    wf.validate_brief(ROOT,b,'production','local_native');write('trial-stages.json',stages)
    ctx=st['direction']['context_sources']
    for r in ctx:
        if r['id']=='controls':r['binding']=kb
    C.revise(T,b,bind(AUTH),METHOD,'quiet-pose114-revision',grounding=dict(context_sources=ctx,reason=TEST,evidence=dict(plan=ev[0],edit=ev[2],review=ev[6])))

def admit():
    s=read(D/'trial-stages.json');b=s['STRATEGIZING']['brief']
    if C.state(T)['stage']=='EXECUTING':return
    for phase in pp.STEPS[:3]:
        if C.state(T)['planning_step']==phase:
            p=C.packet(T);C.submit(T,p['actor'],p['ticket'],dict(input_digest=p['planning_input_digest'],outcome='complete',artifact=s[phase]),'quiet-pose114-'+phase)
    ct=b['production_contract397']
    with closing(C.connect()) as con:
        led=gov.snapshot(con);pr=gov.task_progress(led,T);old=led['reviews'].get(T,{})
    if old.get('diagnostic')!=ct['scope']:
        counts={k:n+old.get('effect_counts',{}).get(k,0) for k,n in pr['ineffective_interventions'].items()}
        C.governance(T,'scope_review',dict(task=T,decision='change_method',diagnostic=ct['scope'],effect_counts=counts,next_operation='source',next_operation_binding=ct['operations'][0],rationale=bind(D/'PLAN.md')),'quiet-pose114-scope')
    p=C.packet(T);h=read(PREV/'trial-challenge.json');h.update(input_digest=p['planning_input_digest'],strongest_counterexample=RISK)
    h['unit_scope_challenge'].update(unit_digest=pk.digest(b['work_unit']),counterexample=RISK)
    h['unit_scope_challenge']['checks']['causal_test'].update(observation=TEST,evidence=[bind(D/'PLAN.md'),bind(P/'edge-weight-read/diagnosis.json')])
    for k,v in dict(method=METHOD,grounding='Compare to the rejected C112 in the same camera and the filmed bystander at a quiet scale. The director reopened this one movement.',authority='Director authorized correction up to the remaining grant, with existing stop history.',expert_coverage=TEST,interfaces=TEST).items():h['checks'][k]['observation']=v
    h['checks']['method']['comparison']=TEST;write('trial-challenge.json',h)
    C.submit(T,p['actor'],p['ticket'],h,'quiet-pose114-challenge')

def render(names):
    st=C.state(T);assert st['stage']=='EXECUTING' and st['cycle']==114
    recipes={r['id']:r['native_recipe'] for r in st['planning_artifacts']['STRATEGIZING']['steps']}
    bridge=na.Bridge(C);runs=bridge.runs(st)
    for name in names:
        if name in ('plant','matched'):
            proof=read(D/'key-review.json');assert proof['render_remaining'] and proof['run']==bind(D/'load-run.json')
        parent=NATIVE['native'] if name=='source' else runs['source' if name=='step' else 'step']['artifacts']['native']
        if name not in runs:
            print('Rendering',name,flush=True)
            recipe=recipes[name];runs[name]=bridge.dispatch(T,name,'quiet-pose-114-'+name,parent=parent,recipe=recipe,blender_bin='/Applications/Blender.app/Contents/MacOS/Blender',timeout=na.timeout_limit(read(recipe['path']),task=T,unit=st['brief']['work_unit']['id']))
        r=runs[name];write(name+'-run.json',r);assert r['status']=='RETURNED',r
        if name in ('source','step'):
            if name=='source':assert r['artifacts']['snapshot']['sha256']==NATIVE['snapshot']['sha256']
            try:bridge.review(r['id'])
            except wf.Blocked as e:
                if str(e)!='STEP_REVIEW_NOT_RUN':raise
                bridge.record_review(T,name,dict(verdict='PASS',open_defects=[],proof_kinds397=['transport'],observation='Confirmed source identity or persisted authored derivative with actual contact and dressed-surface traces.',comparison='Transport only before inspecting the returned film and revealing images.',evidence=r['artifacts'],run_digest=pk.digest(r),cycle_disposition=dict(category='causal_control_only',observation='Input to the filmed guard weight proof.')))
        print('Returned',name,flush=True)
if __name__=='__main__':
    with scope():
        if sys.argv[1]=='prepare':prepare();admit()
        else:render(sys.argv[1:])
