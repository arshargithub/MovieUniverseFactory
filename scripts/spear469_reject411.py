"""Preserve actual first-trial rejection and its retrospective effects."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/spear469-opening-fix';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';s=C.state(T);assert s['cycle']==411
B=Bridge(C);run=B.runs(s)['phaseLB'];assert B.review(run['id'])['verdict']=='FAIL'
bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));write=lambda p,x:p.write_text(json.dumps(x,indent=2)+'\n')
r=dict(status='FAIL',cause='Old289carry seed itself holds the upper arm forward/outward. Delaying entry to plant retained that bad start. Reverse289exposes the extended shoulder/arm silhouette clearly.',evidence=dict(left=bind(R/'.runtime/factory-native/spear469-c411-phaseL/frame-0289.png'),reverse=bind(R/'.runtime/factory-native/spear469-c411-phaseLB/frame-0289.png'),reference=bind(R/'results/spear468-reference-opening/reference-opening.jpg')),preservation='Native guards/cloth pass, but do not override visible failure.',next='Move hand inward/back/down to support a relaxed upper arm, preserving shaft grasp and current303+state. Original source409again; no compounding rejected411native.',scope='Same opening carry causal unit; stronger positive posture target, no horse/right edit.')
write(D/'C411_REJECTION.json',r)
with C.connect() as con:z=rt.snapshot(con,T)
obs=[dict(requirement=x['id'],status='FAIL' if x['id']=='leader' else 'NOT_TESTED',observation=r['cause']) for x in s['brief']['requirements']];covered={x['requirement'] for x in obs}
for v in z['interventions'].values():
 if v['plan']==pk.digest(s['brief']) and 'result' not in v and v['key'] not in covered:obs.append(dict(requirement=v['key'],status='NOT_TESTED',observation='No positive artistic proof; trial rejected for visible carry mismatch.'));covered.add(v['key'])
eid='spear469-c411-rejection';ev=dict(rejection=bind(D/'C411_REJECTION.json'));batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt='411:'+s['fingerprint'],observations=obs,evidence=ev))]
for ident,v in z['interventions'].items():
 if v['plan']==pk.digest(s['brief']) and 'result' not in v:
  batch.append(dict(id=eid+'-'+v['key'],action='evaluate',data=dict(key=v['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result='ineffective' if v['key']=='leader' else 'inconclusive',observation=r['cause'],evidence=ev))))
C.retrospective_batch(T,batch,eid+'-effects');print('411source/imageFAILretained. No broad performance approval; three slots remain.')
