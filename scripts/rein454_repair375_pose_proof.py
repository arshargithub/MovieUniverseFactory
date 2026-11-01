"""Persist only actually inspected375moving-contact pose evidence; AV remains pending."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge,subproof_artifacts
R=Path.cwd();D=R/'results/nihang454-native-resume/repair375';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==375;B=Bridge(C);runs=B.runs(s);run=runs['phase375'];art=subproof_artifacts(s,'phase375',run,runs);dig=pk.digest(dict(version=run['id'],artifacts=art));P='rein_transfer454';bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p))
inspection=json.loads((D/'POSE_ASSESSMENT.json').read_text());assert inspection['status']=='PASS_SCOPED_POSES' and not inspection['open_blocking_visible_defects'];note=inspection['observation']
for p in inspection['evidence']:assert pk.file_hash(R/p['path'])==p['sha256']
for name,r in runs.items():
 assert r['status']=='RETURNED'
 if name!='phase375':B.qualified(r)
 assert not pk.read_json(R,r['artifacts']['scripts']['path']).get('known_source_defects')
g=pk.read_json(R,str((D/'GEOMETRY_FINDING.json').relative_to(R)));assert g['max_deep_inside_vertices']==0 and g['ambiguous']==0 and len(g['frames'])==52
E={}
for k,v in art.items():
 if k.startswith('frame_') or k=='frame' or (k.startswith(('contact375:','edge375:','reverse375:')) and (':frame_' in k or k.endswith(':frame'))):E[k]=dict(binding=v,candidate_digest=dig,mode='image',observation='Actual current contact/edge/reverse/intended frame inspected under the scoped pose criterion; no direct AV.')
E['repair_patch']=dict(binding=art['repair375:patch'],candidate_digest=dig,mode='technical',observation='Actual source-bound native integration evidence with guarded support and transfer. Reviewed52-framequery and pose assessment bound separately in main review; no AVinference.')
sub=dict(criteria=[P],feature='leader-grasp-anatomy',proof_kind='pose_form',conditions=dict(scope='Corrected375right rein-grasp supported contact sampled poses only; no raised left elbow, whole-leader or directAVpass.',native=runs['repair375']['artifacts']['native'],profile='52geometry frames301..352,140source guards and current contact/edge/reverse/intended poses.',pending=['Director313fullspeedAV','Raised left spear elbow','Remaining leader/crowd finish']),contract_checks397=[dict(id=P,status='PASS',observation=note,cells=[dict(id='scoped',status='PASS',evidence=list(E))])],evidence=E)
v=dict(verdict='PASS',observation=note,comparison=inspection['comparison'],open_defects=[],evidence={**run['artifacts'],'inspection':bind(D/'POSE_ASSESSMENT.json'),'geometry':bind(D/'GEOMETRY_FINDING.json')},run_digest=pk.digest(run),proof_kinds397=['transport','pose_form'],subproofs397=[sub],cycle_disposition=dict(category='causal_control_only',observation='Scoped pose proof permits dependent read-only playback. Cycle outcome waits for remaining evidence; AVpending.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id'] in {'preservation',P} else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']})
B.record_review(T,'phase375',v);(D/'c375-phase-review.json').write_text(json.dumps(v,indent=2)+'\n');print('Scoped375pose proof recorded, no cycle or AVacceptance implied.')
