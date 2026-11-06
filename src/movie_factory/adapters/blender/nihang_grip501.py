"""Fixed retained-hand diagnostic; no solver, external input or persistent pose edit."""
import hashlib
import numpy as np
SOURCE='e66b9767e61132291e37fa83f8052ca840caf23565262217af837033f342dea0'
def validate_source(context,marker):
 if context['source']['sha256']!=SOURCE or marker!=1:raise ValueError('GRIP501_EXACT_RETAINED_SOURCE')
def run(bpy,out,loader):
 from mathutils import Matrix
 h=loader('nihang_grip_fk482');fail=loader('nihang_spear436').failure_tools();ctx=fail.native_context(out,h.__file__)
 rig=bpy.data.objects['MF coherent Nihang rig'];validate_source(ctx,rig.get('power482_static'));fail.write_guard(out,ctx,h.SOURCE_GUARD,'source',dict(source_valid=dict(value=0,threshold=0,frame=276,entity='Exact retained482diagnostic source',expected=SOURCE,actual=ctx['source']['sha256'],space='source')));body=bpy.data.objects['MF coherent Nihang body'];scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update()
 names=[n for n in rig.pose.bones.keys() if n.endswith('.L') and n.startswith(('wrist','metacarpal','finger'))];saved={n:rig.pose.bones[n].matrix_basis.copy() for n in names};original={n:np.asarray(b.matrix).copy() for n,b in rig.pose.bones.items()};bones={n:dict(parent=rig.data.bones[n].parent.name if rig.data.bones[n].parent else None,rest_local=[list(r) for r in rig.data.bones[n].matrix_local],posed=[list(r) for r in rig.pose.bones[n].matrix],basis=[list(r) for r in saved[n]]) for n in names}
 groups={g.index:g.name for g in body.vertex_groups if g.name in {f'finger{i}-{j}.L' for i in (1,2) for j in (1,2,3)}}
 def sample():
  ob=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ob.to_mesh(preserve_all_data_layers=True,depsgraph=bpy.context.evaluated_depsgraph_get())
  try:return [dict(index=v.index,world=list(ob.matrix_world@v.co),weights={groups[g.group]:g.weight for g in v.groups if g.group in groups}) for v in me.vertices if sum(g.weight for g in v.groups if g.group in groups)>.25]
  finally:ob.to_mesh_clear()
 posed=sample();neutral=None
 try:
  for n in names:
   if n!='wrist.L':rig.pose.bones[n].matrix_basis=Matrix.Identity(4)
  bpy.context.view_layer.update();neutral=sample()
 finally:
  for n,m in saved.items():rig.pose.bones[n].matrix_basis=m
  bpy.context.view_layer.update()
 drift=max(float(np.max(np.abs(np.asarray(b.matrix)-original[n]))) for n,b in rig.pose.bones.items());restored=sample();skin_drift=max(float(np.linalg.norm(np.array(a['world'])-b['world'])) for a,b in zip(posed,restored))
 if drift>1e-5 or skin_drift>1e-5:raise ValueError('GRIP501_DIAGNOSTIC_RESTORE')
 fail.atomic_json(out/'hand501.json',dict(context=ctx,frame=276,bones=bones,posed=posed,neutral=neutral,rig_world=[list(r) for r in rig.matrix_world],pose_restore_error=drift,skin_restore_error=skin_drift,scope='Static retained482index/thumb rest-versus-posed diagnostic only. No art, contact repair or moving acceptance. Full source pose restored.'))
 fail.write_guard(out,ctx,h.GUARD,'diagnostic_restore',{k:dict(value=drift if k in {'pose','frozen'} else 0,threshold=v,frame=276,entity=k,expected=v,actual=drift if k in {'pose','frozen'} else 0,space='Restored diagnostic state; no candidate or contact claim') for k,v in h.DEFINITION.items()})
 return dict(report='hand501.json')

def influence_support(seed,edges,rings=2):
 """Finite local subdivision-neighbor support, never an unrestricted mask."""
 mask=np.asarray(seed,bool).copy();edges=np.asarray(edges,int).reshape(-1,2)
 if rings!=2 or (len(edges) and (edges.min()<0 or edges.max()>=len(mask))):raise ValueError('GRIP501_SUPPORT_SCOPE')
 for _ in range(rings):
  if len(edges):mask[edges[mask[edges].any(axis=1)].ravel()]=True
 return mask

def index_control(bpy,out,loader,*,thumb_roll=False):
 """One fixed terminal-opening control, grounded by496; no parameter sweep."""
 from mathutils import Matrix,Vector
 import math
 h=loader('nihang_grip_fk482');fail=loader('nihang_spear436').failure_tools();ctx=fail.native_context(out,h.__file__);rig=bpy.data.objects['MF coherent Nihang rig'];validate_source(ctx,rig.get('power482_static'));scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update();body=bpy.data.objects['MF coherent Nihang body'];old={n:np.array(b.matrix) for n,b in rig.pose.bones.items()};target='finger2-3.L';targets={'finger2-2.L':10.,'finger2-3.L':-30.};b=rig.data.bones[target]
 if thumb_roll:targets['finger1-3.L']=10.
 palm=-((rig.data.bones['finger2-1.L'].head_local-rig.data.bones['finger5-1.L'].head_local).normalized().cross((rig.data.bones['finger3-1.L'].head_local-rig.data.bones['wrist.L'].head_local).normalized())).normalized();sign=1 if b.matrix_local.to_3x3().col[0].cross(b.matrix_local.to_3x3().col[1]).dot(palm)>0 else -1
 thumb_groups={body.vertex_groups[f'finger1-{j}.L'].index for j in [1,2,3]};groups={body.vertex_groups[n].index for n in targets};idx_groups={g.index for g in body.vertex_groups if g.name in [f'finger2-{j}.L' for j in [1,2,3]]}
 def sample():
  ob=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ob.to_mesh(preserve_all_data_layers=True,depsgraph=bpy.context.evaluated_depsgraph_get())
  try:return np.array([list(ob.matrix_world@v.co) for v in me.vertices]),np.array([sum(g.weight for g in v.groups if g.group in groups)>1e-7 for v in me.vertices]),np.array([sum(g.weight for g in v.groups if g.group in idx_groups)>.55 for v in me.vertices]),np.array([list(e.vertices) for e in me.edges]),np.array([sum(g.weight for g in v.groups if g.group in thumb_groups)>.55 for v in me.vertices])
  finally:ob.to_mesh_clear()
 before,affected,idx,edges,thumb_idx=sample()
 for name,delta in targets.items():
  bone=rig.data.bones[name];sgn=1 if name.startswith('finger1') or bone.matrix_local.to_3x3().col[0].cross(bone.matrix_local.to_3x3().col[1]).dot(palm)>0 else -1
  rig.pose.bones[name].matrix_basis=rig.pose.bones[name].matrix_basis@Matrix.Rotation(sgn*math.radians(delta),4,'Y' if name.startswith('finger1') else 'X')
 bpy.context.view_layer.update();after,_,_,_,_=sample();raw_affected=affected.copy();affected=influence_support(affected,edges);frozen=max(float(np.max(np.abs(np.asarray(v.matrix)-old[n]))) for n,v in rig.pose.bones.items() if n not in targets);outside=float(np.max(np.linalg.norm(after[~affected]-before[~affected],axis=1)))
 shaft=bpy.data.objects['leader spear shaft'];ob=shaft.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ob.to_mesh()
 try:points=np.array([list(ob.matrix_world@v.co) for v in me.vertices])
 finally:ob.to_mesh_clear()
 centre=points.mean(0);axis=np.array([0.,0.,1.]);q=points-centre;radius=float(np.median(np.linalg.norm(q-np.outer(q@axis,axis),axis=1)));d=after[idx]-centre;penetration=max(0.,float(-(np.linalg.norm(d-np.outer(d@axis,axis),axis=1)-radius).min()))
 td=after[thumb_idx]-centre;thumb_penetration=max(0.,float(-(np.linalg.norm(td-np.outer(td@axis,axis),axis=1)-radius).min()))
 fail.atomic_json(out/'index501.json',dict(context=ctx,frame=276,source=SOURCE,delta_degrees=targets,index_penetration=penetration,thumb_penetration=thumb_penetration,thumb_roll=thumb_roll,outside_affected_skin=outside,frozen_bone_error=frozen,actual_radius=radius,support501=dict(rule='Two evaluated-mesh adjacency rings around directly weighted distal vertices',raw_outside_error=float(np.max(np.linalg.norm(after[~raw_affected]-before[~raw_affected],axis=1))),direct_vertices=int(raw_affected.sum()),support_vertices=int(affected.sum()),total_vertices=len(before)),scope='Static terminal-opening control only. Thumb/contact/moving/artistic approval NOT_RUN. Source482retained separately.'))
 if frozen>1e-5 or outside>1e-5 or penetration>.003 or thumb_penetration>.003:raise ValueError('GRIP501_INDEX_CONTROL_VETO')
 # Preserve the one static pose when a fresh renderer evaluates frame276.
 rig.animation_data.action=rig.animation_data.action.copy()
 for name in targets:
  for prop in ['location','rotation_quaternion','scale']:rig.pose.bones[name].keyframe_insert(data_path=prop,frame=276,group=name)
 bpy.context.view_layer.update();rig['grip501_index_static']=1
 return dict(report='index501.json')

VERIFY_SOURCE='825bdd4688c9fba5f64fc9e58df1680fbc95a65874ff26b2ea0e6c9cbe41d4a5'
def verify(bpy,out,loader):
 """Read-only contact reconciliation on the exact rendered static candidate."""
 from mathutils import Vector
 h=loader('nihang_grip_fk482');j=loader('nihang_joint481');fail=loader('nihang_spear436').failure_tools();ctx=fail.native_context(out,h.__file__)
 if ctx['source']['sha256']!=VERIFY_SOURCE:raise ValueError('GRIP501_EXACT_VERIFY_SOURCE')
 rig=bpy.data.objects['MF coherent Nihang rig'];scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update();M=rig.matrix_world;B=rig.data.bones;body=bpy.data.objects['MF coherent Nihang body'];shaft=bpy.data.objects['leader spear shaft']
 group_names={g.index:g.name for g in body.vertex_groups};ob=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ob.to_mesh(preserve_all_data_layers=True,depsgraph=bpy.context.evaluated_depsgraph_get())
 try:
  vertices=np.array([list(ob.matrix_world@v.co) for v in me.vertices]);sets={}
  for i in range(1,6):sets[str(i)]=np.array([v.index for v in me.vertices if sum(g.weight for g in v.groups if group_names.get(g.group,'').startswith(f'finger{i}-') and group_names.get(g.group,'').endswith('.L'))>.55])
  palm_ix=np.array([v.index for v in me.vertices if sum(g.weight for g in v.groups if group_names.get(g.group,'').endswith('.L') and group_names.get(g.group,'').startswith(('wrist','metacarpal')))>.55]);tip_ix=np.array([v.index for v in me.vertices if sum(g.weight for g in v.groups if group_names.get(g.group)=='finger1-3.L')>.55])
 finally:ob.to_mesh_clear()
 ob=shaft.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ob.to_mesh()
 try:points=np.array([list(ob.matrix_world@v.co) for v in me.vertices])
 finally:ob.to_mesh_clear()
 centre=points.mean(0);axis=np.array([0.,0.,1.]);d=points-centre;radius=float(np.median(np.linalg.norm(d-np.outer(d@axis,axis),axis=1)));paths={}
 for i in range(1,6):
  names=[f'finger{i}-{k}.L' for k in [1,2,3]];paths[str(i)]=np.array([list(M@rig.pose.bones[n].head) for n in names]+[list(M@rig.pose.bones[names[-1]].tail)])
 rest_palm=-((B['finger2-1.L'].head_local-B['finger5-1.L'].head_local).normalized().cross((B['finger3-1.L'].head_local-B['wrist.L'].head_local).normalized())).normalized();W=rig.pose.bones['wrist.L'].matrix@B['wrist.L'].matrix_local.inverted();wp=(M.to_3x3()@W.to_3x3()@rest_palm).normalized();wr=np.array(M@rig.pose.bones['wrist.L'].head);pm=np.mean([paths[str(i)][0] for i in range(2,6)],axis=0);long=pm-wr;length=np.linalg.norm(long);long/=length;pp=vertices[palm_ix];along=(pp-wr)@long;side=(pp-(wr+pm)*.5)@np.array(wp);pp=pp[(along>.2*length)&(along<.9*length)&(side>0)]
 if len(pp)<6:raise ValueError('GRIP501_PALM_REGION')
 def distances(p):
  d=p-centre;return np.linalg.norm(d-np.outer(d@axis,axis),axis=1)-radius
 pen={k:max(0.,float(-distances(vertices[ix]).min())) for k,ix in sets.items()};gaps={k:float(np.abs(distances(vertices[ix])).min()) for k,ix in sets.items()};palmgap=float(np.abs(distances(pp)).min());palmpen=max(0.,float(-distances(pp).min()));sign=1 if B['finger1-3.L'].matrix_local.to_3x3().col[2].dot(rest_palm)>0 else -1;normal=np.array((M.to_3x3()@rig.pose.bones['finger1-3.L'].matrix.to_3x3().col[2]).normalized())*sign;pad=j.terminal_thumb_pad(vertices[tip_ix],paths['1'],normal);padgap=float(np.linalg.norm(pad[:,None]-vertices[sets['2']][None,:],axis=2).min());margins={k:j.enclosure_margins(paths[k],centre,axis).tolist() for k in ['2','3','4','5']};enclosure=max(0.,.001-min(min(v) for v in margins.values()));metrics=dict(shaft_penetration=max(palmpen,*pen.values()),finger_surface_gap=max(gaps[str(i)] for i in range(2,6)),palm_contact_gap=palmgap,thumb_distal_pad_gap=padgap,enclosure_deficit=enclosure);thresholds={k:h.QUALITY_DEFINITION[k] for k in metrics}
 fail.atomic_json(out/'verification501.json',dict(context=ctx,frame=276,metrics=metrics,thresholds=thresholds,per_digit_penetration=pen,per_digit_gaps=gaps,bone_enclosure_margins=margins,actual_radius=radius,all_checked_bounds_pass=all(v<=thresholds[k] for k,v in metrics.items()),scope='Exact rendered candidate read-only numerical contact reconciliation. No anatomical, moving, reviewer or Director acceptance.'))
 return dict(report='verification501.json')
