"""Actual readback verification; no anatomical/moving artistic PASS."""
from pathlib import Path
import json,numpy as np
from movie_factory import production_workflow as w,production_knowledge as p,review_control as rc
from movie_factory.native_admission import Bridge
R=Path.cwd();C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';s=C.state(T);assert s['cycle']==560;B=Bridge(C);run=B.runs(s)['inspectConnection'];assert run['status']=='RETURNED';D=R/'.runtime/factory-native/grip519-c560-inspect';x=json.loads((D/'connection519.json').read_text());z=np.load(D/'connection519.npz');assert x['source_geometry_unchanged'] and x['modifiers_restored'] and x['restored_frame']==276 and x['frames']==list(range(264,289));assert all(z[f'body{f}'].shape==(19158,3) for f in x['frames']);assert all(np.array_equal(z[f'hand{f}'],z['hand276']) for f in x['frames']);assert x['source']['sha256']=='0f3e7357de7681f33d290be69c6b0c53a5a0853874253e712ea2d11338f17924';assert p.file_hash(R/x['source']['path'])==x['source']['sha256']
bind=lambda path:dict(path=path,sha256=p.file_hash(R/path));ev=dict(run['artifacts'],readback=bind(str((D/'connection519.json').relative_to(R))),arrays=bind(str((D/'connection519.npz').relative_to(R))))
note='Actual560source-only readback: all25frames have stable19158basebody vertices; hand62087andbridge933remain independent world-static. Original modifiers/frame/data restored. Frame276isolated arm correction differs~20cmfrom neighbors. No moving grip or whole-arm anatomical pass.'
v=dict(verdict='PASS',observation=note,comparison='Source ownership/correspondence only; no art promotion.',open_defects=[],evidence=ev,run_digest=p.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation=note),requirement_outcomes={r['id']:dict(status='PASS' if r['id'] in ['preservation','ownership455'] else 'NOT_TESTED',observation=note) for r in s['brief']['requirements']})
B.record_review(T,'inspectConnection',v);(R/'results/grip519-moving-connection/c560/transport-review.json').write_text(json.dumps(v,indent=2)+'\n')
print('Actual ownership/correspondence verified; no art acceptance.')
