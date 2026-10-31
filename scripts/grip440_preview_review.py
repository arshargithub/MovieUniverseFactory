"""Record operator-inspected frame batches; never self-pass continuous AV."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang440-grip';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==365;B=Bridge(C);runs=B.runs(s)
for value in sys.argv[1:]:
 i=int(value);assert 0<=i<5;step=f'preview440_{i}';run=runs[step];assert run['status']=='RETURNED'
 fs=sorted(int(k[6:]) for k in run['artifacts'] if k.startswith('frame_'));assert fs
 note=f'Actual hand-region images in native batch{i}, source frames{fs}, inspected in the bound contact grid and representative full contact images. The inward grouped digits, opposed thumb, shaft and wrist/cuff connection retain the qualified364form; no new backwards curl, obvious shaft breakthrough or source-visible detach observed in this scoped region. All source selected-state/dependency checks returned; no known native source defects. These are image/transport checks, not full-speed motion judgment. Elbow90degree target, opposite rein hand, head/clothes/flag and whole leader remain pending/outside this preview.'
 grid=D/f'batch{i}-inspection.jpg';assert grid.is_file()
 v=dict(verdict='PASS',observation=note,comparison='Actual362whole-grasp and364phase controls, physical grip reference and original action timing. Source-frame images do not qualify full-speed AV.',open_defects=[],evidence={**run['artifacts'],'inspected_grid':dict(path=str(grid.relative_to(R)),sha256=pk.file_hash(grid))},run_digest=pk.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation='Read-only actual-frame evidence; no new geometry/pose/artistic milestone or full-speed self-pass.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']})
 B.record_review(T,step,v);(D/f'c365-{step}-review.json').write_text(json.dumps(v,indent=2)+'\n');print(step,'actual frame-region inspection recorded',flush=True)
