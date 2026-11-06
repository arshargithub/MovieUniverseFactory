"""Reference-led whole-hand anatomy diagnostic; closed source, no pose persistence."""
import numpy as np
SOURCE='e66b9767e61132291e37fa83f8052ca840caf23565262217af837033f342dea0'
def run(bpy,out,loader):
 from mathutils import Matrix
 h=loader('nihang_grip_fk482');fail=loader('nihang_spear436').failure_tools();ctx=fail.native_context(out,h.__file__)
 rig=bpy.data.objects['MF coherent Nihang rig']
 if ctx['source']['sha256']!=SOURCE or rig.get('power482_static')!=1:raise ValueError('GRIP502_EXACT_SOURCE')
 fail.write_guard(out,ctx,h.SOURCE_GUARD,'source',dict(source_valid=dict(value=0,threshold=0,frame=276,entity='Exact482retained control',expected=SOURCE,actual=ctx['source']['sha256'],space='source')))
 scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update();body=bpy.data.objects['MF coherent Nihang body'];names=[n for n in rig.pose.bones.keys() if n.endswith('.L') and n.startswith(('wrist','metacarpal','finger'))]
 saved={n:rig.pose.bones[n].matrix_basis.copy() for n in names};all_old={n:np.array(b.matrix) for n,b in rig.pose.bones.items()};groups={g.index:g.name for g in body.vertex_groups}
 def bones():
  return {n:dict(parent=rig.data.bones[n].parent.name if rig.data.bones[n].parent else None,rest=[list(r) for r in rig.data.bones[n].matrix_local],head_rest=list(rig.data.bones[n].head_local),tail_rest=list(rig.data.bones[n].tail_local),matrix=[list(r) for r in rig.pose.bones[n].matrix],basis=[list(r) for r in rig.pose.bones[n].matrix_basis],head=list(rig.pose.bones[n].head),tail=list(rig.pose.bones[n].tail),constraints=[dict(name=c.name,type=c.type,influence=c.influence) for c in rig.pose.bones[n].constraints]) for n in names}
 def mesh():
  dg=bpy.context.evaluated_depsgraph_get();ob=body.evaluated_get(dg);me=ob.to_mesh(preserve_all_data_layers=True,depsgraph=dg)
  try:
   selected={v.index for v in me.vertices if sum(g.weight for g in v.groups if groups.get(g.group) in names)>.25}
   return dict(vertices=[dict(index=v.index,world=list(ob.matrix_world@v.co),normal=list((ob.matrix_world.to_3x3()@v.normal).normalized()),weights={groups[g.group]:g.weight for g in v.groups if g.weight>1e-7}) for v in me.vertices if v.index in selected],faces=[list(p.vertices) for p in me.polygons if all(i in selected for i in p.vertices)],total_vertices=len(me.vertices))
  finally:ob.to_mesh_clear()
 posed=mesh();pb=bones()
 try:
  for n in names:
   if n!='wrist.L':rig.pose.bones[n].matrix_basis=Matrix.Identity(4)
  bpy.context.view_layer.update();neutral=mesh();nb=bones()
 finally:
  for n,m in saved.items():rig.pose.bones[n].matrix_basis=m
  bpy.context.view_layer.update()
 restored=mesh();drift=max(float(np.max(np.abs(np.array(b.matrix)-all_old[n]))) for n,b in rig.pose.bones.items());skin=max(float(np.linalg.norm(np.array(a['world'])-b['world'])) for a,b in zip(posed['vertices'],restored['vertices']))
 if drift>1e-5 or skin>1e-5:raise ValueError('GRIP502_RESTORE')
 fail.atomic_json(out/'anatomy502.json',dict(context=ctx,frame=276,rig_world=[list(r) for r in rig.matrix_world],posed_bones=pb,neutral_bones=nb,posed=posed,neutral=neutral,pose_restore_error=drift,skin_restore_error=skin,scope='All five digits/palm with actual neutral bone matrices, evaluated normals/faces/weights. No persistent edits, contact or anatomical acceptance.'))
 fail.write_guard(out,ctx,h.GUARD,'diagnostic_restore',{k:dict(value=drift if k in {'pose','frozen'} else 0,threshold=v,frame=276,entity=k,expected=v,actual=drift if k in {'pose','frozen'} else 0,space='Restored original source') for k,v in h.DEFINITION.items()})
 return dict(report='anatomy502.json')

def correct(bpy,out,loader):
 """One manual whole-hand flexion redistribution, not parameter/contact search."""
 import math
 from mathutils import Matrix
 h=loader('nihang_grip_fk482');fail=loader('nihang_spear436').failure_tools();ctx=fail.native_context(out,h.__file__);rig=bpy.data.objects['MF coherent Nihang rig']
 if ctx['source']['sha256']!=SOURCE or rig.get('power482_static')!=1:raise ValueError('GRIP502_EXACT_SOURCE')
 scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update();body=bpy.data.objects['MF coherent Nihang body'];B=rig.data.bones
 names=[n for n in rig.pose.bones if n.name.endswith('.L') and n.name.startswith(('finger','metacarpal'))];names=[n.name for n in names]
 old={n:np.array(b.matrix) for n,b in rig.pose.bones.items()};groups={g.index:g.name for g in body.vertex_groups};target={f'finger{i}-{j}.L':(d,0,0) for i in range(2,6) for j,d in enumerate([8,-8,-10],1)};target.update({'finger1-1.L':(12,0,2),'finger1-3.L':(10,0,0)})
 palm=-((B['finger2-1.L'].head_local-B['finger5-1.L'].head_local).normalized().cross((B['finger3-1.L'].head_local-B['wrist.L'].head_local).normalized())).normalized()
 def sample():
  dg=bpy.context.evaluated_depsgraph_get();ob=body.evaluated_get(dg);me=ob.to_mesh(preserve_all_data_layers=True,depsgraph=dg)
  try:
   return np.array([list(ob.matrix_world@v.co) for v in me.vertices]),np.array([sum(g.weight for g in v.groups if groups.get(g.group) in names)>1e-7 for v in me.vertices]),np.array([list(e.vertices) for e in me.edges]),{i:np.array([v.index for v in me.vertices if sum(g.weight for g in v.groups if groups.get(g.group,'').startswith(f'finger{i}-') and groups.get(g.group,'').endswith('.L'))>.55]) for i in range(1,6)}
  finally:ob.to_mesh_clear()
 before,affected,edges,sets=sample()
 for name,(x,y,z) in target.items():
  sign=1 if B[name].matrix_local.to_3x3().col[0].cross(B[name].matrix_local.to_3x3().col[1]).dot(palm)>0 else -1
  delta=Matrix.Rotation(sign*math.radians(x),4,'X')@Matrix.Rotation(math.radians(y),4,'Y')@Matrix.Rotation(math.radians(z),4,'Z');rig.pose.bones[name].matrix_basis=rig.pose.bones[name].matrix_basis@delta
 bpy.context.view_layer.update();after,_,_,_=sample();support=loader('nihang_grip501').influence_support(affected,edges);outside=float(np.max(np.linalg.norm(after[~support]-before[~support],axis=1)));frozen=max(float(np.max(np.abs(np.array(b.matrix)-old[n]))) for n,b in rig.pose.bones.items() if n not in names)
 shaft=bpy.data.objects['leader spear shaft'];ob=shaft.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ob.to_mesh()
 try:points=np.array([list(ob.matrix_world@v.co) for v in me.vertices])
 finally:ob.to_mesh_clear()
 centre=points.mean(0);axis=np.array([0.,0.,1.]);q=points-centre;radius=float(np.median(np.linalg.norm(q-np.outer(q@axis,axis),axis=1)));per={}
 for i,ix in sets.items():
  d=after[ix]-centre;sd=np.linalg.norm(d-np.outer(d@axis,axis),axis=1)-radius;per[str(i)]=dict(penetration=max(0.,float(-sd.min())),gap=float(np.abs(sd).min()))
 fail.atomic_json(out/'fist502.json',dict(context=ctx,frame=276,source=SOURCE,control='MCP-led8/-8/-10 degree redistribution all fingers; thumb base12X2Z and IP10X',targets=target,per_digit=per,outside_hand_skin=outside,frozen_bone_error=frozen,actual_radius=radius,scope='Experimental whole-fist reference control. Actual images must reject fusion/open-palm/hooks. No moving or anatomy approval.'))
 # Persist experimental pose before any render can re-evaluate the source action.
 rig.animation_data.action=rig.animation_data.action.copy()
 for n in target:
  for prop in ['location','rotation_quaternion','scale']:rig.pose.bones[n].keyframe_insert(data_path=prop,frame=276,group=n)
 bpy.context.view_layer.update();render_bones={n:np.array(rig.pose.bones[n].matrix) for n in names};render_skin=sample()[0];render_checks=[]
 # Failed candidates still expose four deliberately unqualified images internally.
 saved_camera=scene.camera
 for view in ['grip481_dorsal','grip481_palmar','grip482_thumb_over','grip481_axial']:
  cam=loader('nihang_control').diagnostic_camera(bpy,view);scene.camera=cam;scene.render.engine='BLENDER_EEVEE';scene.render.resolution_x=scene.render.resolution_y=768;scene.render.resolution_percentage=100;scene.render.filepath=str(out/('UNQUALIFIED-'+view+'.png'));bpy.ops.render.render(write_still=True);bpy.data.objects.remove(cam,do_unlink=True)
  bpy.context.view_layer.update();bone_error=max(float(np.max(np.abs(np.array(rig.pose.bones[n].matrix)-m))) for n,m in render_bones.items());skin_error=float(np.max(np.linalg.norm(sample()[0]-render_skin,axis=1)));render_checks.append(dict(view=view,bone_error=bone_error,skin_error=skin_error))
  if bone_error>1e-5 or skin_error>1e-5:raise ValueError('GRIP502_RENDER_POSE_DRIFT')
 fail.atomic_json(out/'render-pose502.json',dict(checks=render_checks,scope='Actual measured pose and skin held across every diagnostic render; technical image-to-pose correspondence only.'))
 scene.camera=saved_camera
 if outside>1e-5 or frozen>1e-5 or max(v['penetration'] for v in per.values())>.003:raise ValueError('GRIP502_FIST_VETO')
 rig.animation_data.action=rig.animation_data.action.copy()
 for n in target:
  for prop in ['location','rotation_quaternion','scale']:rig.pose.bones[n].keyframe_insert(data_path=prop,frame=276,group=n)
 rig['grip502_static']=1
 return dict(report='fist502.json')
