"""Turn the lower cotton hem back toward the temples and over the dressed ears."""
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def smooth(x):
    t=np.clip(x,0,1);return t*t*(3-2*t)

def turned_hem(bpy,crown,head):
    graph=bpy.context.evaluated_depsgraph_get();skin=BVHTree.FromObject(head,graph)
    edge=np.array([p.co[:] for p in list(crown.data.shape_keys.key_blocks[0].data)[:321]])[:-1]
    az=np.arctan2(edge[:,0],-edge[:,1]);w=smooth((abs(az)-.70)/.49)*smooth((2.20-abs(az))/.30)
    # The loose end leaves the right temple. On the opposite side the
    # existing crossed crown already covers the temple. Return its lining
    # inside that edge instead of extending a second flat flap beneath it.
    left=smooth((az-.27)/.44)*smooth((2.92-az)/.40)
    w*=1-left
    n=20;count=len(edge);xyz=[];gaps=[];uv=[];faces=[]
    for j in range(n+1):
        t=j/n;e=smooth(t)
        for k,(x,y,z) in enumerate(edge):
            a=az[k];d=Vector((float(np.sin(a)),float(-np.cos(a)),0));r=float(np.hypot(x,y))
            end=min(z-.075,-.29-.065*np.sin(1.75*abs(a))+.028*np.sin(3*a))
            zz=z+.026+(end-z-.026)*e*w[k]
            origin=Vector((0,0,float(zz)))+4*d;hit=skin.ray_cast(origin,-d,6)[0]
            inner=float(hit.dot(d)) if hit is not None else r-.06
            wanted=inner+.031+.013*np.sin(np.pi*t)
            rr=(1-e)*(r-.006)+e*wanted
            # A barely raised bias fold breaks up the return and softens the edge.
            rr+=.012*w[k]*np.sin(np.pi*t)**2*np.cos(8*t+2.5*a)
            rr=max(rr,inner+.024 if w[k]>.92 else rr)
            xyz.append((float(d.x*rr),float(d.y*rr),float(zz)))
            if w[k]>.95 and j>8:gaps.append(rr-inner)
            if j<n and w[k]>.001 and w[(k+1)%count]>.001:
                v=j*count+k;v2=j*count+(k+1)%count
                faces.append((v,v+count,v2+count,v2));uv.append((k/count,t))
    # Continue the turn back up inside the outer wraps. Finishing at the
    # lower hem alone leaves a tunnel between cotton and temple when viewed
    # upwards from the side opposite the exposed skin.
    for j in range(1,n+1):
        t=j/n
        for k in range(count):
            a=az[k];d=Vector((float(np.sin(a)),float(-np.cos(a)),0))
            x,y,bottom=xyz[n*count+k]
            z=bottom+(1.05-bottom)*t
            hit=skin.ray_cast(Vector((0,0,float(z)))+4*d,-d,6)[0]
            r=(float(hit.dot(d))+.039) if hit is not None else float(np.hypot(x,y))
            xyz.append((d.x*r,d.y*r,float(z)))
            if w[k]>.001 and w[(k+1)%count]>.001:
                last=(n+j-1)*count
                v=last+k;v2=last+(k+1)%count
                faces.append((v,v+count,v2+count,v2))
    # A Punjabi crown is worn over a close inner wrap. Carry the lining
    # across the brow undercloth as one continuous course; a side-only flap
    # leaves a direct, lengthwise view along the slot at its front edge.
    start=len(xyz)
    for j in range(n+1):
        t=j/n
        for k in range(count):
            a=az[k];aa=abs(a)
            low=-.40+1.38*(1-smooth((aa-.34)/.83))+.60*smooth((aa-2.0)/.63)
            low+=left[k]*max(0.,edge[k,2]+.14-low)
            z=low+(1.22-low)*t
            d=Vector((float(np.sin(a)),float(-np.cos(a)),0))
            hit=skin.ray_cast(Vector((0,0,float(z)))+4*d,-d,6)[0]
            r=(float(hit.dot(d)) if hit is not None else np.hypot(*edge[k,:2]))+.012
            xyz.append((d.x*r,d.y*r,float(z)))
            if j:
                v=start+(j-1)*count+k;v2=start+(j-1)*count+(k+1)%count
                faces.append((v,v+count,v2+count,v2))
    m=bpy.data.meshes.new('Cotton turned back toward the temple');m.from_pydata(xyz,[],faces);m.update()
    ob=bpy.data.objects.new('Crown lining | fitted lower selvage',m);bpy.context.scene.collection.objects.link(ob);ob.parent=head
    mat=crown.data.materials[-1];m.materials.append(mat);m.polygons.foreach_set('use_smooth',np.ones(len(m.polygons),bool))
    layer=m.uv_layers.new(name='Cotton grain');idx=np.empty(len(m.loops),'i');m.loops.foreach_get('vertex_index',idx)
    coords=np.c_[(idx%count)/count*3.2,(idx//count)/n*.19+.47];layer.data.foreach_set('uv',coords.astype('f').ravel())
    wall=ob.modifiers.new('Cotton return thickness','SOLIDIFY');wall.thickness=.010;wall.offset=-1.
    return dict(temple_hem_vertices=len(xyz),temple_hem_faces=len(faces),temple_gap_min=float(min(gaps)),temple_gap_median=float(np.median(gaps)))
