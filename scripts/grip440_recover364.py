"""Retain actual transferred source; correct failed read-only evidence framing.

No replay of failed363edge job and no new authoring. This is a newly charged
364 evidence cycle under the same five-cycle grant.
"""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,failure_recovery438 as fr
from movie_factory.native_admission import Bridge
R=Path.cwd();D=Path('results/nihang440-grip');O=Path('results/nihang429-leader');T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==363;B=Bridge(C);runs=B.runs(s);bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p))
note='Actual363contact303/333/350/367inspected: grouped inward digits and opposed thumb remain consistent on shaft, with connected cuff/wrist. Numerical140frame preservation and six skin samples pass. Edge diagnostic failed source-persistence because its recipe selected303while source is saved333; snapshots explicitly record333versus303. This is a control recipe mistake, not evidence of new authored anatomy drift. Retain its failed native record and charge363; no replay/free retry. New364read-only evidence uses selected333andincludes333in each frame set. Saved363transfer native remains transport-reviewed only until revealing controls complete.'
run=runs['contact440'];v=dict(verdict='PASS',observation=note,comparison='Actual362static source form, actual four363contact views and unchanged original-action shaft. Partial component only.',open_defects=[],evidence=run['artifacts'],run_digest=pk.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation='Actual contact component retained; edge/source persistence still failed, no aggregate pose proof.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']})
B.record_review(T,'contact440',v);(D/'c363-contact-review.json').write_text(json.dumps(v,indent=2)+'\n')
(D/'RECOVERY364.md').write_text('#363 technical evidence failure,364 remedy\n\n'+note+'\n')
out=dict(observation=note,statuses={'preservation':'PASS','grip_transfer440':'NOT_TESTED'},meta={'__worker__':'FAIL','__requirements__':'NOT_TESTED','__allowance__':'NOT_TESTED'},evidence={'contact':runs['contact440']['artifacts']['frame'],'failed_edge_snapshot':runs['edge440']['artifacts']['snapshot'],'source_snapshot':runs['transfer440']['artifacts']['snapshot']})
(R/'results/nihang439-grasp/c363-judgment.json').write_text(json.dumps(out,indent=2)+'\n')
# Close existing same-plan retrospective effects before the next admission.
from movie_factory import retrospective as rt
eid='grip440-c363-evidence-failure';obs=[dict(requirement=q['id'],status=out['statuses'].get(q['id'],'NOT_TESTED'),observation=note) for q in s['brief']['requirements']]+[dict(requirement=k,status=v,observation=note) for k,v in out['meta'].items()]
with C.connect() as con:retro=rt.snapshot(con,T)
batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt='grip440-c363',observations=obs,evidence=out['evidence']))];lookup={x['requirement']:x['status'] for x in obs}
for ident,item in retro['interventions'].items():
 if item['plan']!=pk.digest(s['brief']) or 'result' in item:continue
 status=lookup.get(item['key'],'NOT_TESTED');batch.append(dict(id=eid+'-'+item['key'],action='evaluate',data=dict(key=item['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result='effective' if status=='PASS' else 'ineffective' if status=='FAIL' else 'inconclusive',observation=note,evidence=out['evidence']))))
with C.connect() as con:already=con.execute('SELECT1 FROM retrospective_events WHERE task=? AND event_id=?'.replace('SELECT1','SELECT 1'),(T,eid)).fetchone()
if not already:C.retrospective_batch(T,batch,eid+'-batch')
b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);oldsteps=s['planning_artifacts']['STRATEGIZING']['steps'];steps=[];ops=[]
def add(name,recipe,deps,requires,produces,parent=None):
 p=D/f'c364-{name}-recipe.json';p.write_text(json.dumps(recipe,indent=2)+'\n');b['source_bindings'][str(p)]=bind(p);z=dict(id=name,kind='proof',depends_on=deps,requirements=[q['id'] for q in b['requirements']],acceptance='Transferred hand pose/source evidence only; elbow90degree/right hand/whole leader/Director AV remain pending.',native_recipe=bind(p))
 if parent:z['native_parent']=parent
 steps.append(z);ops.append(dict(id=name,**{'class':'control'},requires=requires,produces=produces,prerequisite_steps=deps,recipe=bind(p)))
native=s['brief']['production_contract397']['input_proofs'][0]['artifact'];base=dict(frame=333,width=576,height=576,samples=8)
add('static440',dict(base,operation='nihang_save'),[],['target_form'],['transport'],native)
transfer=runs['transfer440']['artifacts']['native'];b['source_bindings'][transfer['path']]=transfer
add('source440',dict(base,operation='nihang_save'),['static440'],[],['transport'],transfer)
for name in ['contact440','edge440','chain440','phase440']:
 z=next(x for x in oldsteps if x['id']==name);r=pk.read_json(R,z['native_recipe']['path']);r['frame']=333;r['frames']=sorted(set(r['frames']+[333]));deps=['source440'] if name!='phase440' else ['source440','contact440','edge440','chain440'];add(name,r,deps,['transport'],['transport','pose_form'] if name=='phase440' else ['transport'])
d=b['production_contract397'];d['operations']=ops;d['input_proofs'][0]['consumer_steps']=['static440'];sc=d['scope'];sc.update(first_operation='static440',question='Do corrected333-selected controls qualify the unchanged actual363moving grasp?',changes=[dict(domain='diagnostic_source_persistence',control='selected333_in_every_evidence_frame_set')],discriminator='No-edit save of362qualified input, no-edit363transfer source, revealing contact/edge/support/phase at saved333with333in every list.',smaller_proof='Actual selected source equality and first303/333contact/edge controls.',failure_next='Retain any actual new failure; no replay or threshold change. Remaining440grant at most three charged cycles before this reservation.');next(x for x in sc['children'] if x['id']=='HL-transfer')['operation_ids']=[x['id'] for x in ops]
b.update(strategy='Reuse the actually saved363transfer, not re-author it. First consume canonical362form, then save the retained363transport as no-edit source. Every control selects saved333and includes333in its list; inspect actual contact/edge/arm and intended phase. '+note,early_proof=sc['discriminator'])
u=b['work_unit'];u.update(id='grip440-evidence364',edit_kinds=['read_only_evidence'],operations=['nihang_save','nihang_frames']);u['causal_experiment'].update(unknown=sc['question'],hypothesis='The failed persistence check was caused by303selection versus source333; corrected no-edit controls preserve source exactly and reveal unchanged positive grasp.',discriminator=sc['discriminator'],failure_response=sc['failure_next'],evidence=[bind(D/'RECOVERY364.md')]);u['scope_challenge'].update(observation='One read-only evidence/persistence repair, retained qualified source form and saved transfer; no anatomical change.',counterexample='If333control still drifts or actual grasp/arm fails visually, the causal diagnosis is insufficient.',evidence=[bind(D/'RECOVERY364.md')]);d['failure_policy438']['scope_digest']=fr.scope_digest(b)
for p in [D/'RECOVERY364.md',D/'c363-contact-review.json']:b['source_bindings'][str(p)]=bind(p)
kt=pk.read_json(R,b['knowledge_task']);kt['id']='grip440-evidence364';kt['inputs'][str(D/'RECOVERY364.md')]=pk.file_hash(D/'RECOVERY364.md');kt['inputs'][transfer['path']]=transfer['sha256'];p=D/'c364-knowledge-task.json';p.write_text(json.dumps(kt,indent=2));packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];b['knowledge_task']=str(p);b['knowledge_digest']=packet['packet_digest'];b['source_bindings'][str(p)]=bind(p);next(x for x in src if x['id']=='controls')['binding']=bind(p)
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');(O/'c364-brief.json').write_text(json.dumps(b,indent=2));(O/'c364-steps.json').write_text(json.dumps(steps,indent=2))
C.revise(T,b,bind(D/'DIRECTOR.md'),'363actual read-only edge selected303against saved333source; ordinary charged technical failure retained.364reuses saved transfer with correct333controls, no new target/authoring or free replay.','grip440-evidence364-revision',grounding=dict(context_sources=src,reason=note,evidence=dict(recovery=bind(D/'RECOVERY364.md'),source=transfer)))
with C.connect() as con:gs=gov.snapshot(con);p=gov.task_progress(gs,T);previous=gs['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision='split',diagnostic=sc,effect_counts={k:v+previous.get('effect_counts',{}).get(k,0) for k,v in p['ineffective_interventions'].items()},next_operation=ops[0]['id'],next_operation_binding=ops[0]),'grip440-evidence364-scope')
print('364evidence replan;363failure charged, source retained, no native replay.')
