"""Local serial402planning transport, with explicit reviewed judgments; no worker."""
import json,copy
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,planning_pipeline as pp,expert_planning as ep,retrospective as rt
r=Path(__file__).resolve().parents[1];o=r/'results/horse402';c=wf.Controller(r,'.runtime/factory-entry.sqlite3');task='sikh335-supporting-appearance';bind=lambda p:dict(path=p,sha256=pk.file_hash(r/p))
def write(n,v):
 p=o/n;t=json.dumps(v,indent=2)+'\n'
 if p.exists():assert p.read_text()==t,n
 else:p.write_text(t)
 return bind(str(p.relative_to(r)))
b=pk.read_json(r,'results/horse402/revised-brief.json');b['work_unit']['cycle_window']=[267,269];
for path in list(b['source_bindings']):
 if path.startswith('src/movie_factory/') or path=='scripts/horse402_prepare.py':b['source_bindings'][path]=bind(path)
steps=pk.read_json(r,'results/horse402/steps.json');steps[0]['requirements']=[q['id'] for q in b['requirements']];human=bind('results/horse402/REQUEST.md')
# Ancestors carry only this known bounded envelope, not a made-up release forecast.
for n in ['release01','trailer01','nihang-form']:
 a=write('allocation-'+n+'.json',dict(decision='approve_governance_allocation',node=n,old_limit=0,new_limit=8,human_source=human))
 c.governance(task,'allocation',dict(node=n,limit=8,authority=a),'horse402-allocate-'+n)
c.governance(task,'node',dict(id='free-donor-abhay402',kind='family',parent='nihang-form',limit=4,purpose='At most4cycles qualify exact free donor; never revive retired inherited anatomy',authority=human),'horse402-family')
c.governance(task,'rebind',dict(task=task,node='free-donor-abhay402',authority=human),'horse402-rebind')
a=write('task-allocation.json',dict(decision='approve_task_allocation',task=task,old_allocation=0,new_allocation=4,human_source=human))
c.governance(task,'task_allocation',dict(task=task,allocation=4,authority=a),'horse402-task-allocation')
assignment=dict(node='nihang-form',limit=4,operations=['construction','native_transport','key_pose_render','review'],recipes=[x['native_recipe']['sha256'] for x in steps],acknowledges_retirement=True,new_variants=False,renew_automatically=False)
a=write('exception.json',dict(decision='approve_governance_exception',task=task,assignment=assignment,human_source=human,scope='402starts399bounded source qualification; old anatomy stays retired'))
c.governance(task,'exception',dict(assignment=assignment,authority=a),'horse402-source-exception')
s=c.state(task);request=pk.read_json(r,'results/horse402/request.json');request.update(continuation=True);write('continuation-request.json',request);c.route_request('horse402-continuation',request,continuation=task)
# Exact scope and first operation bind canonical retained feature age50.
with c.connect() as con:gv=gov.snapshot(con);progress=gov.task_progress(gv,task);old=gv['reviews'].get(task,{})
effects={f:n+old.get('effect_counts',{}).get(f,0) for f,n in progress['ineffective_interventions'].items()}
c.governance(task,'scope_review',dict(task=task,decision='split',diagnostic=b['production_contract397']['scope'],effect_counts=effects,next_operation='import',next_operation_binding=b['production_contract397']['operations'][0]),'horse403-recovery-scope')
# No old failed source/study silently becomes a new donor geometry authority.
for q in b['requirements']:
 m=b['expert_plan']['realizations'][q['id']];m['derivation']=q['criterion']+' Source-first staged proof; previous local graft is retired.'  # Original qualified anatomy studies remain target interpretation, never donor geometry.
for beat in b['expert_plan']['beats']:beat['framing']='Neutral unoccluded720px front/side/oblique wholehorse and forequarter. Raised/continuous evidence belongs to subsequent proof.'
b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b)
# Grounding is explicit authority/history reconciliation, never blanket adoption of old recipes.
context=s['direction']['context_sources'];uses={};mapping={}
for x in context:
 reason=('Apply latest402source-first scope and free-only bounds.' if x['id']=='director402' else 'Retain this original direction/evidence and its limited historical scope.402changes construction source; no rejected method or old artPASS is inherited.')
 uses[x['id']]=dict(disposition='apply' if x['required'] else 'context_only',reason=reason,implication='Use reference roles, protected action, failure-seeking same-film floor and unchanged task investment; current strategy overrides stale construction assumptions.')
 mapping[x['id']]=dict(requirements=['preservation','form','interfaces','evidence','whole_look'],reason=reason)
g=dict(reference_readiness=b['reference_readiness'],uses=uses,knowledge_uses={k:v['reason'] for k,v in b['knowledge_mapping'].items()},reconciliation='Latest402starts bounded replacement source;401mechanics enforced, historical failures and age retained. Clay source proof does not qualify motion/coat.',unresolved=[])
d=dict(reference_readiness=b['reference_readiness'],reference_mapping=b['reference_mapping'],requirements=b['requirements'],beats=b['expert_plan']['beats'],derivations={k:{f:m[f] for f in pp.DERIVATION_FIELDS} for k,m in b['expert_plan']['realizations'].items()},context_mapping=mapping,knowledge_mapping=b['knowledge_mapping'])
st=dict(brief=b,steps=steps,method_choice=dict(chosen=b['strategy'],alternatives='Reject candidate if anatomy requires rebuilding; remaining ceiling may test another free source. Old graft/sculpt approach stays retired.',evidence_status='hypothesis',discriminating_test=b['early_proof']),resource_scope='Same appearance task267/269; conservative4candidate cycles within8shared envelope; local serial CPU; no spend/model/provider/upload.',replan_triggers='Any source or poseform failure; no anatomical rebuilding or lowering accepted action.')
for stage,artifact in [('GROUNDING',g),('DERIVING',d),('STRATEGIZING',st)]:
 state=c.state(task)
 if state.get('planning_step')!=stage:continue
 p=__import__('movie_factory.production_contracts',fromlist=['expand_packet402']).expand_packet402(c.packet(task));v=dict(input_digest=p['planning_input_digest'],outcome='complete',artifact=artifact);write('recovery403-'+stage.lower()+'.json',v);c.submit(task,p['actor'],p['ticket'],v,'horse402-recovery403-'+stage)
# Fresh method challenge, not a generated assertion of visual success.
observations=dict(grounding='402explicitly selects replacement qualification; all60historysources and required actual excerpts retained; reviewed390excerpt focuses failed cause, not obsolete recipe.',expert_coverage='Neutral anatomy/ownership/camera proof is separated from raised deformation and AV. No finishing or rig transplantation before positive targetform.',film_alignment='Clay exposes form; unarmored plausible majestic horse still needs later same-film coat/tack/leader integration. Does not lower acceptedPashtun.',preferences='No routine algorithm gate or incremental failure handoff; firstcandidate4shared ceiling, no anatomy campaign or paidfallback.',reference_roles='Physical photos govern anatomy; Directorvideo governs faithful action; acceptedfilm governs finishing; old spatialstudy not imported or used as target.',method='Fixed-source importonly is transport. Actual front/side/oblique image reviews alone can qualify neutral targetform. Bad neutral disproves viability before retarget.',interfaces='SourceGLB remains immutable. Acceptednative action and oldrig are read-only. Future newrig pose and leader/tack interfaces remain unqualified.',efficient_quality='Cheap worst-view first and no finish until form; preserve cumulative261history/age50, exact newsource exception, no generic method renewal.',authority='402get-going activates conservative399qualification;8is agent ceiling rather than fictitious numerical quotation. No AWS, provider, model or spending authority.')
challenge=dict(outcome='admit',issues=[],checks={k:dict(status='PASS',observation=v,comparison='Current402scope versus source399license/metadata,379physical reference and397/401governance.',source_ids=['director402','target379']) for k,v in observations.items()},strongest_counterexample='Neutral can pass while shoulders collapse in rear; this plan deliberately stops at targetform and cannot qualify posed or continuous performance.',unit_scope_challenge=dict(unit_digest=pk.digest(b['work_unit']),counterexample='Texture, flattering view or clay-only pass cannot prove powerful living rear.',checks={k:dict(status='PASS',observation=v,evidence=[human,bind('results/horse402/STRATEGY.md')]) for k,v in dict(independent_outcome='Neutral source is independently rejectable',coupled_context='Whole horse and root/neck interfaces visible',positive_target='Supported muscular mass, distinct roots, ordinary proportions',causal_test='Source replacement rather than another graft variant',interfaces='Raised, continuous and leader/contact revalidation mandatory').items()}),reference_checks={k:dict(status='PASS',observation='Existing actual anatomy/action/film sources cover this aspect; scope exclusions remain. No newgeneratedphysicalreference needed.',counterexample='A reference supplies target, not proof donor reaches it.',evidence=[x['binding'] for x in b['references'] if x['id'] in {'horse_form','accepted_film'}]) for k in b['reference_readiness']['decisions']})
challenge['reference_challenge']=dict(readiness_digest=pk.digest(b['reference_readiness']),checks=challenge.pop('reference_checks'))
p=__import__('movie_factory.production_contracts',fromlist=['expand_packet402']).expand_packet402(c.packet(task));challenge['input_digest']=p['planning_input_digest'];write('recovery403-challenge.json',challenge);c.submit(task,p['actor'],p['ticket'],challenge,'horse402-recovery403-challenge')
print(c.state(task)['stage'])
