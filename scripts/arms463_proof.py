"""Record only individually written, actually inspected outcome judgments."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge,subproof_artifacts
R=Path.cwd();D=R/'results/workflow463-outcome-review';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);O=D/f'c{s["cycle"]}';B=Bridge(C);runs=B.runs(s);last='clothFilm' if 'clothFilm' in runs else 'viewFilm';run=runs[last];producer='flag463' if 'flag463' in runs else 'author463';a=json.loads((O/'ASSESSMENT.json').read_text());art=subproof_artifacts(s,last,run,runs);candidate=dict(version=run['id'],artifacts=art);dig=pk.digest(candidate);bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p))
assert a['native']==runs[producer]['artifacts']['native'] and a['status'] in {'PASS_SCOPED_IMAGES','FAIL_SCOPED_IMAGES'}
E={}
for k,v in art.items():
 if Path(v['path']).suffix.lower() in {'.png','.jpg','.jpeg'}:E[k]=dict(binding=v,candidate_digest=dig,mode='image',observation='Actual native output; specific compared feature is in the individual outcome cell.')
E['native463']=dict(binding=a['native'],candidate_digest=dig,mode='technical',observation='Exact authored derivative, not an artistic verdict.')
cells=a['cells'];assert set(c['id'] for c in cells)==set(s['brief']['outcome_review463']['claims'])
from arms463_evidence import attach_cell
for c in cells:attach_cell(E,c)
status='PASS' if a['status']=='PASS_SCOPED_IMAGES' else 'FAIL';kind='pose_form' if s['brief']['outcome_review463']['level'] in {'pose','integration'} else 'target_form';checks=[dict(id='leader',status=status,observation=a['observation'],cells=cells)]
for extra in a.get('extra_contract_checks397',[]):
 for c in extra['cells']:
  c['evidence']=[next(k for k,e in E.items() if e['binding']==v) for v in c.pop('image_bindings')]+['native463']
 checks.append(extra)
criteria=[x['id'] for x in checks]
assert status!='PASS' or all(x['status']=='PASS' and all(c['status']=='PASS' for c in x['cells']) for x in checks)
sub=dict(criteria=criteria,feature='leader-grasp-anatomy',proof_kind=kind,conditions=dict(unit=s['brief']['work_unit']['id'],scope=a['scope'],native=a['native'],qualified_frames_per_region=a.get('qualified_frames_per_region',{}),unqualified_intervals=a.get('unqualified_intervals',{}),pending=['Director313AV','Broader leader finish']),contract_checks397=checks,evidence=E)
from movie_factory import production_contracts as pc
pc.review(R,s['brief'],candidate,sub,subset=criteria)
v=dict(verdict=status,observation=a['observation'],comparison=a['comparison'],open_defects=a['open_defects'],evidence=run['artifacts']|{'inspection':bind(O/'ASSESSMENT.json')},run_digest=pk.digest(run),proof_kinds397=['transport',kind] if status=='PASS' else ['transport'],subproofs397=[sub] if status=='PASS' else [],cycle_disposition=dict(category='causal_control_only' if status=='PASS' else 'art_rejected',observation=a['scope']),requirement_outcomes={r['id']:dict(status=next((x['status'] for x in checks if x['id']==r['id']), 'PASS' if r['id'] in {'preservation','ownership455'} else 'NOT_TESTED'),observation=next((x['observation'] for x in checks if x['id']==r['id']), 'No new proof claimed outside the current causal unit; source/ownership guard only.')) for r in s['brief']['requirements']})
B.record_review(T,last,v);(O/'proof-review.json').write_text(json.dumps(v,indent=2)+'\n');print('Recorded',status,s['brief']['work_unit']['id'],'individual paired claims, not Director motion approval')
