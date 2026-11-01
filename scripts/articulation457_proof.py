"""Record only an actually inspected, source-bound component proof."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge,subproof_artifacts
R=Path.cwd();D=R/'results/nihang457-articulation';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);B=Bridge(C);mode=sys.argv[1];assert mode in {'target','pose','cloth'}
assert not s['brief'].get('outcome_review463'), 'Use individual paired outcome463 judgments; legacy shared-PASS helper is historical only.'
name=mode+'Film';runs=B.runs(s);run=runs[name];art=subproof_artifacts(s,name,run,runs);dig=pk.digest(dict(version=run['id'],artifacts=art));kind='target_form' if mode=='target' else 'pose_form';unit=s['brief']['work_unit']['id'];criterion='flag455' if mode=='cloth' else 'leader';producer=('source457' if 'source457' in runs else 'flag457') if mode=='cloth' else 'target457' if mode=='target' else 'transfer457';native=runs[producer]['artifacts']['native'];bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));assessment=D/f'c{s["cycle"]}-{mode}-ASSESSMENT.json';a=json.loads(assessment.read_text());assert a['status']=='PASS_SCOPED_IMAGES' and not a['open_blocking_visible_defects'] and a['native']==native
for item in a['evidence']:assert pk.file_hash(R/item['path'])==item['sha256']
for n,r in runs.items():
 if n==name:continue
 # Only actual ancestors of this proof must qualify; later planned steps are absent.
 if n==producer or n.startswith(mode) or (mode=='pose' and n.startswith('target')):B.qualified(r)
 assert r['status']=='RETURNED'
E={k:dict(binding=v,candidate_digest=dig,mode='image',observation=a['observation']) for k,v in art.items() if Path(v['path']).suffix.lower() in {'.png','.jpg','.jpeg'}}
E['authored_native']=dict(binding=native,candidate_digest=dig,mode='technical',observation='Actual saved derivative matching inspected controls; scoped proof only.')
sub=dict(criteria=[criterion],feature='leader-grasp-anatomy',proof_kind=kind,conditions=dict(unit=unit,scope=a['scope'],native=native,profile=a['profile'],pending=['Director313fullspeedAV','Final combined leader review','Broader leader/crowd finish']),contract_checks397=[dict(id=criterion,status='PASS',observation=a['observation'],cells=[dict(id='scoped',status='PASS',evidence=list(E))])],evidence=E)
review=dict(verdict='PASS',observation=a['observation'],comparison=a['comparison'],open_defects=[],evidence=run['artifacts']|{'inspection':bind(assessment)},run_digest=pk.digest(run),proof_kinds397=['transport',kind],subproofs397=[sub],cycle_disposition=dict(category='scoped_image_proof_pass' if mode!='target' else 'causal_control_only',observation=a['scope']),requirement_outcomes={r['id']:dict(status='PASS' if r['id'] in {criterion,'preservation','ownership455'} else 'NOT_TESTED',observation=a['observation']) for r in s['brief']['requirements']})
B.record_review(T,name,review);(D/f'c{s["cycle"]}-{mode}-review.json').write_text(json.dumps(review,indent=2)+'\n');print(unit,kind,'scoped image/source proof recorded; no DirectorAVor global production approval.')
