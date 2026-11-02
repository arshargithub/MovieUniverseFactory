"""Close a manually observed failed rein trial without false art/transport claims."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,retrospective as rt
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/arms466-rein-response';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);n=s['cycle'];B=Bridge(C);run=B.runs(s)['phaseR'];p=D/f'C{n}_REJECTION.json';a=json.loads(p.read_text());assert a['status']=='FAIL_SCOPED_IMAGES';note=a['observation'];bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p))
# This operation produces transport only. The picture returned correctly; the
# artistic rejection is recorded separately and blocks all further construction.
v=dict(verdict='PASS',observation='Transport only: returned image/source bindings verified. ARTISTIC CANDIDATE REJECTED: '+note,comparison='Actual failing image/source assessment; no artistic proof produced.',open_defects=[],evidence=run['artifacts']|{'assessment':bind(p)},run_digest=pk.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='art_rejected',observation=note),requirement_outcomes={q['id']:dict(status='NOT_TESTED',observation='No artistic qualification from successful picture transport; actual leader failure recorded in scoped outcome.') for q in s['brief']['requirements']});
if B.review(run['id']) is None:B.record_review(T,'phaseR',v)
# Existing transport receipt is immutable; scoped artistic failure follows below.
with C.connect() as con:r=rt.snapshot(con,T)
eid=f'rein466-c{n}-method-outcome';obs=[dict(requirement=q['id'],status='FAIL' if q['id']=='leader' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']];covered={x['requirement'] for x in obs}
for z in r['interventions'].values():
 if z['plan']==pk.digest(s['brief']) and 'result' not in z and z['key'] not in covered:obs.append(dict(requirement=z['key'],status='NOT_TESTED',observation='Trial stopped at known arm/task failure; no outside qualification.'));covered.add(z['key'])
ev=dict(assessment=bind(p));items=[dict(id=eid,action='outcome',data=dict(role='production',attempt=str(n)+':'+s['fingerprint'],observations=obs,evidence=ev))]
for ident,z in r['interventions'].items():
 if z['plan']==pk.digest(s['brief']) and 'result' not in z:items.append(dict(id=eid+'-'+z['key'],action='evaluate',data=dict(key=z['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result='ineffective' if z['key']=='leader' else 'inconclusive',observation=note,evidence=ev))))
C.retrospective_batch(T,items,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'FAIL',eid+'-finish')
(D/f'c{n}-handler-source.py.snapshot').write_bytes((R/'src/movie_factory/adapters/blender/nihang_rein466.py').read_bytes())
print(n,'internally rejected/closed; remaining',C.governance_status(T)['remaining'])
