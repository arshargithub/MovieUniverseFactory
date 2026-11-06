"""Read-only cause proof and inert proposed patch; no native edits/dispatch."""
from pathlib import Path
import difflib,hashlib,json,ast
import numpy as np
R=Path.cwd();D=R/'results/grip502-fist';source=R/'src/movie_factory/adapters/blender/nihang_grip_donor502.py';old=source.read_text();new=old
changes=[('direction=prox-w;direction/=np.linalg.norm(direction);target=w+direction*.010','forearm_direction=prox-w;forearm_direction/=np.linalg.norm(forearm_direction);target=w+forearm_direction*.010'),('abs(dist@direction)','abs(dist@forearm_direction)'),('register(V,cap,normal,target,direction,ring,centre','register(V,cap,normal,target,forearm_direction,ring,centre'),('direction=rest_m-rest_w;direction/=np.linalg.norm(direction)','rest_direction=rest_m-rest_w;rest_direction/=np.linalg.norm(rest_direction)'),('projection=(rest_points-rest_w)@direction','projection=(rest_points-rest_w)@rest_direction'),('rest_direction=direction.tolist()','rest_direction=rest_direction.tolist()'),('distal=(d@direction)<.003','distal=(d@forearm_direction)<.003'),('trim(bpy,body,w,direction,out','trim(bpy,body,w,forearm_direction,out')]
for before,after in changes:
 assert new.count(before)==1,before
 new=new.replace(before,after)
guard="  check_parent=rig.pose.bones[rig.data.bones['wrist.L'].parent.name];expected_forearm_axis=np.array(rig.matrix_world@check_parent.head)-w;expected_forearm_axis/=np.linalg.norm(expected_forearm_axis)\n  if np.linalg.norm(forearm_direction-expected_forearm_axis)>1e-6:raise ValueError('GRIP502_POSED_AXIS_ROLE')\n"
assert new.count(' if posedcut:\n')==1
new=new.replace(' if posedcut:\n',' if posedcut:\n'+guard)
new=new.replace('mask502=mask_report,','pose_forearm_axis=forearm_direction.tolist() if wristfit else None,mask502=mask_report,')
ast.parse(new);proposed=D/'nihang_grip_donor502.py.proposed';proposed.write_text(new);(D/'AXIS_FIX_PROPOSED.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='a/src/movie_factory/adapters/blender/nihang_grip_donor502.py',tofile='b/src/movie_factory/adapters/blender/nihang_grip_donor502.py')))
q=json.loads((D/'INTERFACE521.json').read_text());native=json.loads((R/'.runtime/factory-native/grip502-c524-gripTarget/donor502.json').read_text());w=np.array(q['wrist']);posed=np.array(q['forearm_direction']);rest=np.array(native['mask502']['rest_direction']);rows=[]
from movie_factory.adapters.blender.nihang_grip_trim502 import inside
for sample in q['actual_skin_samples']:
 p=next(x['world'] for x in json.loads((R/'.runtime/factory-native/grip502-c521-gripTarget/interface-probe502.json').read_text())['records'] if x['pixel']==sample['pixel']);p=np.array(p);rows.append(dict(pixel=sample['pixel'],wrong_rest_projection_m=float((p-w)@rest),correct_posed_projection_m=float((p-w)@posed),wrong_cutter_contains=bool(inside(p[None,:],w,rest)[0]),correct_cutter_contains=bool(inside(p[None,:],w,posed)[0])))
assert not any(x['wrong_cutter_contains'] for x in rows)
assert all(x['correct_cutter_contains'] for x in rows)
# Static proof of the intended data-flow partition, without executing bpy.
tree=ast.parse(new);run=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='run');assignments={n.id for x in ast.walk(run) if isinstance(x,(ast.Assign,ast.AugAssign)) for n in ast.walk(x.target if isinstance(x,ast.AugAssign) else ast.Tuple(elts=x.targets,ctx=ast.Load())) if isinstance(n,ast.Name)}
assert 'direction' not in assignments and {'forearm_direction','rest_direction'}<=assignments
assert source.read_text()==old
x=dict(status='SOURCE_CAUSE_CONFIRMED_NATIVE_FIX_NOT_RUN',original_source=dict(path=str(source.relative_to(R)),sha256=hashlib.sha256(source.read_bytes()).hexdigest()),proposed=dict(path=str(proposed.relative_to(R)),sha256=hashlib.sha256(proposed.read_bytes()).hexdigest()),axis_angle_degrees=float(np.degrees(np.arccos(np.clip(posed@rest,-1,1)))),samples=rows,actual_sample_regression=True,active_source_unchanged=True,scope='Confirmed deterministic axis overwrite explains incorrect mask/cutter region and self-consistent numerical check. No new native correction or rendered closure, no artist acceptance. Proposed source only; additional finite grant required before application/Blender verification.')
(D/'AXIS_CAUSE524.json').write_text(json.dumps(x,indent=2)+'\n');print(json.dumps(x,indent=2))
