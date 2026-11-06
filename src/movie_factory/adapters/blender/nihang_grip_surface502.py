"""Exact existing film pigment reuse and bounded shaft grip finishing."""
import numpy as np

def uv_coordinates(points):
 p=np.asarray(points,float)[:,:2];lo=p.min(0);span=p.max(0)-lo
 if np.min(span)<1e-5 or not np.isfinite(p).all():raise ValueError('GRIP502_UV_EXTENT')
 return (p-lo)/span

def apply_skin(mesh,body,points,*,bpy=None,native_uv=False):
 mat=body.data.materials[0];nodes=mat.node_tree.nodes
 def vector(kind,value):return any(n.type=='VECT_MATH' and n.operation==kind and np.linalg.norm(np.array(n.inputs[1].default_value)-value)<1e-5 for n in nodes)
 if not vector('MULTIPLY',np.array([.23,.23,0])) or not vector('ADD',np.array([.01,.75,0])):raise ValueError('GRIP502_PIGMENT_SHADER_SCOPE')
 uv,transfer=native_coordinates(bpy,body,[v.co[:] for v in mesh.vertices]) if native_uv else (uv_coordinates(points),None);layer=mesh.uv_layers.new(name='502 featureless pigment only');coords=np.array([uv[l.vertex_index] for l in mesh.loops]);layer.data.foreach_set('uv',coords.ravel());mesh.materials.clear();mesh.materials.append(mat)
 return dict(native_uv_transfer=transfer,material=mat.name,unchanged_body_material_shared=True,uv_bounds=[uv.min(0).tolist(),uv.max(0).tolist()],sampled_rectangle=[.01,.75,.24,.98],scope='Reuse exact unchanged featureless body pigment shader. No facial feature transfer or new skin palette; UV only, no geometry edit.')

def collar(bpy,scene,centre,z,grip_radius,core_radius,material):
 if not .005<core_radius<=grip_radius<.02:raise ValueError('GRIP502_COLLAR_RADII')
 rings=[(-.07,core_radius+.00005),(-.06,grip_radius),(.06,grip_radius),(.07,core_radius+.00005)];count=96;vertices=[(centre[0]+r*np.cos(a),centre[1]+r*np.sin(a),z+h) for h,r in rings for a in np.linspace(0,2*np.pi,count,endpoint=False)];faces=[(j*count+i,j*count+(i+1)%count,(j+1)*count+(i+1)%count,(j+1)*count+i) for j in range(3) for i in range(count)]
 mesh=bpy.data.meshes.new('502 tapered wood grip');mesh.from_pydata(vertices,[],faces);mesh.update();ob=bpy.data.objects.new('502 static local wood grip collar',mesh);scene.collection.objects.link(ob);mesh.materials.append(material)
 for p in mesh.polygons:p.use_smooth=True
 return ob,dict(core_radius=core_radius,grip_radius=grip_radius,length=.14,taper_each_end=.01,scope='Only existing local grip collar; original shaft, pose, tip, flag and length untouched.')


def native_coordinates(bpy,body,points):
 from mathutils import Vector
 from mathutils.bvhtree import BVHTree
 from mathutils.geometry import barycentric_transform
 dg=bpy.context.evaluated_depsgraph_get();ob=body.evaluated_get(dg);mesh=ob.to_mesh(preserve_all_data_layers=True,depsgraph=dg)
 try:
  if not mesh.uv_layers.active:raise ValueError('GRIP502_NATIVE_UV_MISSING')
  mesh.calc_loop_triangles();verts=[ob.matrix_world@v.co for v in mesh.vertices];triangles=[tuple(t.vertices) for t in mesh.loop_triangles];uv=mesh.uv_layers.active.data;triuv=[[Vector((*uv[i].uv,0)) for i in t.loops] for t in mesh.loop_triangles];tree=BVHTree.FromPolygons(verts,triangles,all_triangles=True);out=[];distances=[]
  for p in points:
   location,normal,index,distance=tree.find_nearest(Vector(p))
   if index is None or distance>.12:raise ValueError('GRIP502_NATIVE_UV_DISTANCE')
   a,b,c=triangles[index];u,v,w=triuv[index];mapped=barycentric_transform(location,verts[a],verts[b],verts[c],u,v,w);out.append(mapped[:2]);distances.append(distance)
 finally:ob.to_mesh_clear()
 result=np.asarray(out,float)
 if not np.isfinite(result).all() or result.min()<-.00001 or result.max()>1.00001:raise ValueError('GRIP502_NATIVE_UV_DOMAIN')
 return np.clip(result,0,1),dict(method='Native body surface nearest-triangle barycentric UV, original geometry unchanged',vertices=len(points),maximum_distance=float(max(distances)),p95_distance=float(np.percentile(distances,95)),scope='UV only; exact unchanged featureless pigment shader, not identity/face-feature transfer or geometric fitting.')
