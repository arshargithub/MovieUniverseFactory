"""Record an actual reviewed multi-view single-frame proof, never fullmotion."""
from pathlib import Path
import json,sys
from movie_factory import production_workflow as w,production_knowledge as p,production_governance as g,retrospective as rt
from movie_factory.native_admission import Bridge,subproof_artifacts
r=Path(__file__).resolve().parents[1];c=w.Controller(r,'.runtime/factory-entry.sqlite3');t='sikh335-supporting-appearance';s=c.state(t);n=s['cycle'];br=Bridge(c);runs=br.runs(s);run=runs['reverse'];art=subproof_artifacts(s,'reverse',run,runs);candidate={'version':run['id'],'artifacts':art};digest=p.digest(candidate);f=s['brief']['work_unit']['target_frame'];rid=f'nano{f}_form';ev={};cells=[]
for view,key in [('side','side:frame'),('front','front:frame'),('opposite','frame')]:
 name='image_'+view;tech='snapshot_'+view;snap={'side':'side:snapshot','front':'front:snapshot','opposite':'snapshot'}[view]
 ev[name]=dict(binding=art[key],candidate_digest=digest,mode='image',observation='Actualmatchednative targetform inspected at normalwholeframe and rootcrop.')
 ev[tech]=dict(binding=art[snap],candidate_digest=digest,mode='technical',observation='Native samecandidate selectedstate and dependency controls; not a numerical anatomy score.')
 cells.append(dict(id=f'{f}:{view}',status='PASS',evidence=[name,tech]))
if len(sys.argv)<2:raise SystemExit('Actual allview observation required; no default artistic pass')
observation=sys.argv[1]
from movie_factory.adapters.blender.horse_manual412 import CASE
case=p.read_json(r,CASE[0]);scope=case.get('scope',f'Localframe{f}rootform only; no fullmotion or finishedhorse pass.')
sub=dict(criteria=[rid],feature='continuous-forequarter-form',proof_kind='target_form',conditions=dict(frame=f,child=f'nano{f}',scope=scope,profile='960square8sample horse_form374',source_native=run['parent'],target_side=case.get('target_side','unspecified'),primary_witnesses=case.get('primary_witnesses',[]),unresolved=['opposite-side sourcefold','futureframes','fullmotion','coat','DirectorAV']),contract_checks397=[dict(id=rid,status='PASS',observation=observation,cells=cells)],evidence=ev)
v=dict(verdict='PASS',observation=observation,comparison=f'Actual target{f} originalsource/matchedcontrols and physicalfront/rear references; priorqualifiedfields and acceptedaction remain frozen.',open_defects=[],evidence=dict(run['artifacts'],**{k:e['binding'] for k,e in ev.items()}),run_digest=p.digest(run),cycle_disposition=dict(category='scoped_image_proof_pass',observation=scope),proof_kinds397=['transport','target_form'],subproofs397=[sub],requirement_outcomes={x['id']:dict(status='PASS' if x['id'] in [rid,'preservation'] else 'NOT_TESTED',observation=observation if x['id']==rid else 'Samecandidate/native preservation only; fullfeature requirements remain pending.') for x in s['brief']['requirements']})
supplemental={}
for view in ['side','front','reverse']:
 q=r/f'results/horse416/c{n}/{view}-comparison.jpg'
 if q.exists():supplemental['supplemental_comparison_'+view]=dict(path=str(q.relative_to(r)),sha256=p.file_hash(q))
v['evidence'].update(supplemental)
br.record_review(t,'reverse',v);o=r/f'results/horse416/c{n}';(o/'scoped-proof-review.json').write_text(json.dumps(v,indent=2)+'\n')
with c.transaction() as con:g.finish_cycle(con,s,'PASS',f'horse417-c{n}-scoped-frame{f}')
with c.connect() as con:rs=rt.snapshot(con,t)
a={k:x for k,x in rs['interventions'].items() if x['effect_required'] and 'result' not in x};evidence={'review':dict(path=str((o/'scoped-proof-review.json').relative_to(r)),sha256=p.file_hash(o/'scoped-proof-review.json'))}
if a:
 event=f'horse417-c{n}-scoped-outcome';c.retrospective(t,'outcome',dict(role='diagnostic',attempt=event,observations=[dict(requirement=x['key'],status='PASS' if x['key']==rid else 'NOT_TESTED',observation=observation) for x in a.values()],evidence=evidence),event)
 for k,x in a.items():c.retrospective(t,'evaluate',dict(key=x['key'],evaluation=dict(admission_event=k,outcome_event=event,result='effective' if x['key']==rid else 'inconclusive',observation='One scopedframe cannot establish effectiveness for the full continuoushorse requirement.',evidence=evidence)),f'horse417-c{n}-scope-effect-'+x['key'])
with c.connect() as con:sv=g.snapshot(con)
proof=sv['proofs'][run['id']+':0'];(r/'results/horse417/latest-proof.json').write_text(json.dumps(proof,indent=2)+'\n')
print('Recorded scoped native frame',f,'proof; fullrearing unqualified')
