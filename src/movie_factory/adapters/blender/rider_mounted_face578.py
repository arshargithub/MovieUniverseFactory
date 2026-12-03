"""Fit the cotton to the evaluated, posed actor in the crown's coordinate system."""
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def fit(bpy, crown, panel, layout, output):
    graph=bpy.context.evaluated_depsgraph_get()
    frame=crown.matrix_world.inverted()
    surfaces={}
    for obj in bpy.context.scene.objects:
        if obj.hide_render or (obj.name!='Sikh rider head' and not obj.name.startswith(('Beard |','Moustache |'))):
            continue
        evaluated=obj.evaluated_get(graph)
        mesh=evaluated.to_mesh()
        try:
            if not mesh or not len(mesh.polygons):continue
            mesh.calc_loop_triangles()
            xyz=np.empty(3*len(mesh.vertices),'f')
            mesh.vertices.foreach_get('co',xyz)
            mat=np.asarray(frame@evaluated.matrix_world)
            points=xyz.reshape(-1,3)@mat[:3,:3].T+mat[:3,3]
            tri=np.empty(3*len(mesh.loop_triangles),dtype=np.int32)
            mesh.loop_triangles.foreach_get('vertices',tri)
            surfaces[obj.name]=BVHTree.FromPolygons(points.tolist(),tri.reshape(-1,3).tolist(),all_triangles=True)
        finally:
            evaluated.to_mesh_clear()
    angles=np.linspace(-1.66,1.66,165);heights=np.linspace(-2.3,.38,124)
    rad=np.zeros((len(heights),len(angles)))
    for i,angle in enumerate(angles):
        v=Vector((np.sin(angle),-np.cos(angle),0))
        for j,z in enumerate(heights):
            start=v*3;start.z=z
            rad[j,i]=max([0.]+[p.dot(v) for surf in surfaces.values() if (p:=surf.ray_cast(start,-v,3.)[0]) is not None])
    np.savez_compressed(output/'posed-facial-envelope.npz',angle=angles,z=heights,radius=rad)
    def radius(points):
        x,y,z=points.T
        a=np.interp(np.arctan2(x,-y),angles,np.arange(len(angles)))
        h=np.interp(z,heights,np.arange(len(heights)))
        lo=np.minimum(a.astype(int),len(angles)-2);i=np.minimum(h.astype(int),len(heights)-2)
        u=a-lo;f=h-i
        return (1-f)*((1-u)*rad[i,lo]+u*rad[i,lo+1])+f*((1-u)*rad[i+1,lo]+u*rad[i+1,lo+1])
    def intersections(p):
        pts,faces=layout(p)
        b=BVHTree.FromPolygons(pts.tolist(),faces)
        return {k:len(v.overlap(b)) for k,v in surfaces.items()}
    q=panel.copy();before=intersections(q)
    demand=np.zeros(len(q))
    for j,row in enumerate(panel[13:61],13):
        samples=np.vstack([row[:-1]*(1-u)+row[1:]*u for u in (0.,.33,.67,1.)])
        demand[j]=max(0.,float(np.max(radius(samples)-np.hypot(samples[:,0],samples[:,1])))+.045)
    j=np.arange(len(q));demand=np.maximum.reduce([v-.035*np.abs(j-i) for i,v in enumerate(demand)])
    w=np.clip((j-10)/7,0,1)*np.clip((64-j)/7,0,1)
    radial=q.mean(1)[:,:2];radial/=np.linalg.norm(radial,axis=1)[:,None]
    q[:,:,:2]+=(w*np.maximum(0,demand))[:,None,None]*radial[:,None,:]
    # A fine curl may lie between the sampled rays. Validate and resolve
    # against actual evaluated triangles, in material coordinates.
    correction=np.zeros(len(q))
    locked=set()
    for iteration in range(20):
        pts,faces=layout(q);sheet=BVHTree.FromPolygons(pts.tolist(),faces)
        touching={b for tree in surfaces.values() for a,b in tree.overlap(sheet)}
        if not touching:break
        ids=np.array([min(faces[b]) for b in touching])
        rows=np.unique(np.where(ids<187,ids//11,17+(ids-187)//31))
        locked.update(int(i) for i in rows if i<11 or i>63)
        work=rows[(rows>=11)&(rows<=63)]
        if not work.size:break
        distance=np.min(np.abs(j[:,None]-work[None,:]),axis=1)
        amount=.021*np.exp(-(distance/3.)**2)*w
        q[:,:,:2]+=amount[:,None,None]*radial[:,None,:]
        correction+=amount
    return q,dict(solver_extra_mm=float(correction.max()*87.72),static_locked_rows=sorted(locked),surfaces=list(surfaces),before=before,after=intersections(q),max_offset_mm=87.72*float(max(demand)))
