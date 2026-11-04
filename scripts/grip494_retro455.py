"""Close unmeasured454retro scopes honestly, then admit455test; no new cycles."""
import copy
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt
R=Path.cwd();T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==455
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p))
ev=dict(failure=bind('results/grip494-native/C454_REVIEW.json'),strategy=bind('results/grip494-native/c455/STRATEGY.md'),authority=bind('results/review492-astra-screen/DIRECTOR494.md'))
old=bind('results/grip494-native/brief.json');oldhash=pk.digest(pk.read_json(R,old['path']));source='native-review:grip494-c454-inspectGrip'
with C.connect() as con:z=rt.snapshot(con,T)
pending={k:v for k,v in z['gates'].items() if v['status']=='TESTING' and v['plan']==oldhash}
unmeasured=[k for k in pending if k in ['__planning__','__requirements__','geography']]
if unmeasured:C.note_unmeasured_historical_scope(T,old,source,ev,'grip494-454-missing-scopes',keys=unmeasured)
batch=[]
for k,v in pending.items():
 outcome='grip494-454-missing-scopes:observation' if k in unmeasured else source
 batch.append(dict(id='grip494-454-retro-close-'+k,action='evaluate',data=dict(key=k,evaluation=dict(admission_event=v['admitted_event'],outcome_event=outcome,result='inconclusive',observation='454target failed actual thumb/shaft contact and visible anatomy, recorded in C454_REVIEW. The source-only transport recorded these artistic/meta scopes NOT_TESTED; no effective intervention or artistic success claimed. Preserve actual failure separately;455tests diagnosed bound/branch.',evidence=ev))))
if batch:C.retrospective_batch(T,batch,'grip494-454-close-unmeasured')
with C.connect() as con:
 z=rt.snapshot(con,T)
 previous_responses={e['data']['key']:e['data'] for e in rt.events(con,T) if e['kind']=='response'}
b=s['brief'];batch=[]
for k,gate in z['gates'].items():
 if gate['status']!='OPEN':continue
 response=copy.deepcopy(previous_responses[k]);response.pop('event',None);response.pop('key',None)
 response.update(cause='454native thumb fit crossed shaft; shared wrist28degree cap precluded measured67degree exterior direction.',uncertainty=b['work_unit']['causal_experiment']['unknown'],change_or_retain_rationale=b['strategy'],test=b['early_proof'],plan=pk.digest(b),gate_digest=pk.digest(gate),evidence=ev)
 response['scope_assessment'].update(unit_digest=pk.digest(b['work_unit']),reason='Same local thumb-origin unit;455isolates confirmed solver cap and branch.')
 response['causal_assessment'].update(category='execution',changed_prediction='Native shortest-arc exterior seed can reach around shaft without inherited thumb axial roll; anatomy/contact vetoes unchanged.',previous_result='45417.527mmshaft penetration and visible through-pole thumb; no retained improvement.')
 response['reference_assessment'].update(readiness_digest=pk.digest(b['reference_readiness']),evidence=list(ev.values()))
 eid='grip494-455-retro-'+k
 batch.append(dict(id=eid+'-response',action='response',data=dict(key=k,response=response)))
 batch.append(dict(id=eid+'-admit',action='admit',data=dict(key=k,challenge=dict(response_event=eid+'-response',counterexample='Wider thumb bound permits reach but can still deform web or crush contact; all actual images and unchanged protection/contact limits veto.',evidence=ev,checks={key:dict(status='PASS',observation=value) for key,value in dict(causal_test=b['early_proof'],actual_method=b['strategy'],preservation='450fingers/wrist/shaft and accepted motion fixed; no native master overwritten.',authority='Nine remaining490grip cycles;494Astra default. No new cycles, spending or qualification.').items()}))))
for item in batch:C.retrospective(T,item['action'],item['data'],item['id'])
print('454unmeasured scopes closed without success;455actual bound/branch test admitted')
