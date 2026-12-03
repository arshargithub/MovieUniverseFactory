"""Measure actual evaluated mesh sections at the seated shoulder and far-ear tuck."""
import numpy as np

def sections(bpy,crown,keys,material,ear_level=.27):
    from mathutils import Matrix
    key=keys['Cover tucked above left ear']
    prior=key.value
    samples={}
    for covered,axis,level,axes,ranges in [
        (False,0,-1.23,(1,2),((-2.1,.30),(-3.8,-.70))),
        (True,2,ear_level,(0,1),((.55,1.50),(-.57,.40))),
    ]:
        key.value=float(covered);bpy.context.view_layer.update()
        dg=bpy.context.evaluated_depsgraph_get()
        objects=[(crown,'crown')]
        if covered:
            head=bpy.data.objects.get('Sikh rider head')
            if head:objects.append((head,'head'))
        else:
            for name in ('Rider | continuous tailored riding coat','Rider | wrapped inner collar','Rider | cut leather band','Rider | band fittings','Rider | buckle and stitching'):
                objects.append((bpy.data.objects[name], 'garment' if 'coat' in name or 'collar' in name else 'leather'))
        paths={}
        for ob,tag in objects:
            obj=ob.evaluated_get(dg);mesh=obj.to_mesh()
            try:
                mesh.calc_loop_triangles()
                xyz=np.empty(len(mesh.vertices)*3,np.float32);mesh.vertices.foreach_get('co',xyz)
                mat=np.asarray(crown.matrix_world.inverted() @ obj.matrix_world)
                verts=xyz.reshape(-1,3)@mat[:3,:3].T+mat[:3,3]
                ids=np.empty(len(mesh.loop_triangles)*3,np.int32);mesh.loop_triangles.foreach_get('vertices',ids)
                ids=ids.reshape(-1,3)
                dif=verts[:,axis]-level;heights=dif[ids]
                active=np.where((heights.min(1)<0)&(heights.max(1)>=0))[0]
                for k in active:
                    tri=ids[k];out=[]
                    for a,b in [(tri[0],tri[1]),(tri[1],tri[2]),(tri[2],tri[0])]:
                        if (dif[a]<0)==(dif[b]<0):continue
                        f=dif[a]/(dif[a]-dif[b]);v=verts[a]+f*(verts[b]-verts[a]);out.append(v[list(axes)])
                    if len(out)!=2:continue
                    pair=np.asarray(out)
                    if any(pair[:,i].max()<lo or pair[:,i].min()>hi for i,(lo,hi) in enumerate(ranges)):continue
                    label=tag
                    if ob==crown and mesh.materials[mesh.loop_triangles[int(k)].material_index] and mesh.materials[mesh.loop_triangles[int(k)].material_index].name==material.name:label='shamla'
                    paths.setdefault(label,[]).append(np.round(pair,5).tolist())
            finally:obj.to_mesh_clear()
        samples['far_ear' if covered else 'shoulder']=dict(axis=axis,level=level,axes=axes,ranges=ranges,paths=paths)
    key.value=prior;bpy.context.view_layer.update()
    return samples
