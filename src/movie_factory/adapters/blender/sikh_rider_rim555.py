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

def retaining_course(bpy, head, crown, root, h):
    """Turn two faces of the existing inner wrap around the receiving temple.

    The top edge reuses actual lining vertices. The two free lower selvages
    admit the tip of the main cloth, much like the opening between two wraps.
    """
    import bmesh
    from pathlib import Path

    dye = root/'results/sikh555-rider/indigo-crown-repaired.png'
    h.checked(dye, 'd199ddd94e10f09ce9b8242eca60823dd87a0e29042fb872a6d39e9523ea9f79')
    atlas = next(n for n in crown.data.materials[0].node_tree.nodes
                 if n.type == 'TEX_IMAGE' and Path(n.image.filepath).name == 'cloth-final.png')
    atlas.image = bpy.data.images.load(str(dye)); atlas.image.pack()
    pattern = root/'results/sikh555-rider/clear-cheek-cotton.npz'
    h.checked(pattern, 'da453c0bb8e5b0d591e8349784cb17dc8a9873a8dd7a1efeabedd02cd1a0b099')
    with np.load(pattern, allow_pickle=False) as data:
        panel = data['q']
    indices = np.arange(78*11).reshape(78,11)
    quads = np.stack((indices[:-1,:-1], indices[1:,:-1], indices[1:,1:], indices[:-1,1:]), axis=-1)
    fabric = BVHTree.FromPolygons(panel.reshape(-1,3).tolist(),quads.reshape(-1,4).tolist())
    def hit(surface, x, y, z, direction, distance):
        p=surface.ray_cast(Vector((x,float(y),float(z))),Vector((direction,0,0)),distance)[0]
        return p.x if p is not None else np.nan
    lining=bpy.data.objects['Crown lining | fitted lower selvage']
    mesh=lining.data
    bm=bmesh.new(); bm.from_mesh(mesh); bm.verts.ensure_lookup_table()
    # The last course of turned_hem is the fitted inner cap. Choose its
    # native vertices in spatial order along the left temple above the ear.
    start=(41+17)*320
    anchors=sorted((v for v in list(bm.verts)[start:start+320]
                    if v.co.x>.65 and -.285 < v.co.y < .205),key=lambda v:v.co.y)
    if len(anchors)<14 or min(v.co.z for v in anchors)<.86:
        raise ValueError('Unusable native temple seam')
    y=np.array([v.co.y for v in anchors])
    z=np.linspace(.548,.820,92)
    ny,nz=len(y),len(z)
    # Sample between the stitches as well. The fabric is markedly curved
    # in this position; a coarse fitted backing can spear through a pleat.
    ys=np.linspace(y[0],y[-1],4*(ny-1)+1);ncol=len(ys)
    Y,Z=np.meshgrid(ys,z);shape=Y.shape
    front=np.full(shape,np.nan);back=front.copy()
    for idx in np.ndindex(shape):
        yy,zz=Y[idx],Z[idx]
        front[idx]=hit(fabric,1.75,yy,zz,-1,1.0)
        back[idx]=hit(fabric,.75,yy,zz,1,1.0)
    valid=np.isfinite(front)&np.isfinite(back)
    if valid.sum()<90:raise ValueError('Insufficient cloth under the left temple')
    def envelope(a,outer):
        # Extend the measured edge a few millimetres beyond the terminal
        # to make a rounded, open fabric pocket rather than a hard ridge.
        a=np.where(valid,a,np.nan)
        for _ in range(4):
            p=np.pad(a,1,mode='edge')
            local=np.stack([p[i:i+nz,j:j+ncol] for i in range(3) for j in range(3)])
            a=(np.fmax.reduce(local) if outer else np.fmin.reduce(local))
        for _ in range(max(shape)):
            missing=~np.isfinite(a)
            if not missing.any():break
            p=np.pad(a,1,mode='edge')
            neighbours=np.stack([p[i:i+nz,j:j+ncol] for i,j in ((0,1),(2,1),(1,0),(1,2))])
            count=np.isfinite(neighbours).sum(0)
            a=np.where(missing&(count>0),np.nansum(neighbours,axis=0)/np.maximum(count,1),a)
        return a + (.020 if outer else -.020)
    near,far=envelope(back,False),envelope(front,True)
    crown_points=[p.co[:] for p in list(crown.data.shape_keys.key_blocks[0].data)[:56175]]
    outer=BVHTree.FromPolygons(crown_points,[tuple(p.vertices) for p in crown.data.polygons[:174*320]])
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    # Both leaves lie inside the dark outer wrap; the inner leaf stays off
    # the actor. They converge above the tip and end in an actual sewn seam.
    for idx in np.ndindex(shape):
        yy,zz=Y[idx],Z[idx]
        sr=hit(skin,1.8,yy,zz,-1,1.35);cr=hit(outer,1.8,yy,zz,-1,1.35)
        if not np.isfinite(sr+cr):raise ValueError('Left temple outside the cotton crown')
        near[idx]=np.clip(near[idx],sr+.009,cr-.023)
        far[idx]=np.clip(far[idx],near[idx]+.004,cr-.011)
        taper=smooth((zz-.704)/.116)
        far[idx]=(1-taper)*far[idx]+taper*(sr+.020)
        near[idx]=(1-taper)*near[idx]+taper*(sr+.017)
    uv=bm.loops.layers.uv.active
    for depth,slot in ((near,'Inner'),(far,'Outer')):
        mat=mesh.materials[0].copy();mat.name='Temple fold | '+slot
        mesh.materials.append(mat);material=len(mesh.materials)-1
        def face(vertices,row):
            poly=bm.faces.new(vertices);poly.material_index=material;poly.smooth=True
            if uv:
                for loop in poly.loops:
                    co=loop.vert.co;loop[uv].uv=(.68+co.y*.32,.62+co.z*.20)
        previous=None
        for row in range(nz):
            strip=[bm.verts.new((d,yy,z[row])) for d,yy in zip(depth[row],ys)]
            if previous:
                for j in range(ncol-1):
                    vs=[previous[j],previous[j+1],strip[j+1],strip[j]]
                    face(vs if slot=='Outer' else list(reversed(vs)),row)
            previous=strip
        # Fine contact mesh fans into the unaltered vertices of the lining.
        for j,(first,last) in enumerate(zip(anchors,anchors[1:])):
            left=4*j
            for k in range(left,left+4):
                face([previous[k],previous[k+1],first],nz)
            face([previous[left+4],last,first],nz)
    bm.to_mesh(mesh);bm.free();mesh.update()
    lining['retainer_seam_count']=len(anchors)
    return {'sewn_vertices':len(anchors),'sampled_footprint':int(valid.sum()),'opening_z':float(z[0])}
