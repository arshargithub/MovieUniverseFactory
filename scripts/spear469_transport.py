"""Returned-source transport only; actual pose/temporal judgment stays separate."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/spear469-opening-fix';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);B=Bridge(C);name=sys.argv[1];run=B.runs(s)[name];assert run['status']=='RETURNED';assert not pk.read_json(R,run['artifacts']['scripts']['path']).get('known_source_defects')
note='Actual returned source/output bindings verified; no art or audiovisual qualification.'
if name in ['inspect469','carry469']:
 p=Path(run['artifacts']['native']['path']).parent/'spear469.json';x=pk.read_json(R,str(p));assert all(v['value']<=v['threshold'] for v in x['guard'].values())
 note+=' Actual numerical source/frozen/length/localhand/grasp/rein and current-input flag guards pass. Reach/mesh-clearance findings still require source/visible interpretation.'
v=dict(verdict='PASS',observation=note,comparison='Actual source-bound numerical guards and saved outputs only.',open_defects=[],evidence=run['artifacts'],run_digest=pk.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation=note),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']})
if name=='phaseLB' and s['cycle']==411:
 defect='Actual L289control retains raised/outward upper arm from the old carry seed; delaying the plant alone does not establish compact reference carry.'
 v.update(verdict='FAIL',observation=defect,comparison='Original450/460/471compact carry versus actual411L289whole-arm image; numerical preservation is not compact posture.',open_defects=[defect],proof_kinds397=[],cycle_disposition=dict(category='art_rejected',observation=defect))
 v['evidence']=dict(run['artifacts'],revealing_negative=dict(path='.runtime/factory-native/spear469-c411-phaseL/frame-0289.png',sha256=pk.file_hash(R/'.runtime/factory-native/spear469-c411-phaseL/frame-0289.png')))
 v['requirement_outcomes']={q['id']:dict(status='FAIL',observation=defect+' This rejected proof cannot qualify this step requirement; passing numeric preservation remains separately recorded.') for q in s['brief']['requirements']}
B.record_review(T,name,v);(D/f'c{s["cycle"]}-{name}-transport.json').write_text(json.dumps(v,indent=2)+'\n');print(name,v['verdict'],'source/image review recorded, not AV approval');raise SystemExit(2 if v['verdict']=='FAIL' else 0)
