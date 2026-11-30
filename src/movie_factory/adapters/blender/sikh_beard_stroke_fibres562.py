"""Root the three photographed/painted curling outlines into the existing volumetric beard."""
import json
import numpy as np

def grow(bpy,head,root,h,geo):
    path=root/'results/sikh562-groom/traced-free-strokes.npz';h.checked(path,'87926eaa0b503844d30996f99f0b7aed18bfdc7fd7b5e1569274d8d6364860ed')
    d=np.load(path,allow_pickle=False);rng=np.random.default_rng(217562)
    H=np.asarray(head.matrix_world);scale=768/(3.82*1.15)
    owners=[bpy.data.objects[k] for k in ('Beard | outer draped groups','Beard | hanging wavy lower growth','Beard | neighbouring growth and open tips','Beard | lower jaw fine and coarse locks')]
    cloud=[]
    for ob in owners:
        pts,_=geo.surface(ob);T=np.asarray(ob.matrix_world)
        cloud.append(pts[::2,:3]@T[:3,:3].T+T[:3,3])
    world=np.vstack(cloud)
    c=bpy.data.curves.new('Photographed ends | rooted spatial outlines','CURVE');c.dimensions='3D';c.bevel_depth=.00245;c.bevel_resolution=1
    ob=bpy.data.objects.new('Beard | individually traced free curls',c);bpy.context.scene.collection.objects.link(ob);ob.parent=head
    for v in [.006,.012,.023,.041,.061]:
        mat=bpy.data.materials.new('Fine wave | brown black hair');mat.use_nodes=True
        bs=mat.node_tree.nodes['Principled BSDF'];bs.inputs['Base Color'].default_value=(v,v*.81,v*.67,1)
        bs.inputs['Roughness'].default_value=.77;bs.inputs['Specular IOR Level'].default_value=.12;c.materials.append(mat)
    t=np.linspace(0,1,d['paths'].shape[1])
    by=[]
    for view,k in enumerate(['front','profile','left']):
        C=np.asarray(json.loads((root/f'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-{k}/frames.json').read_text())['frames'][0]['camera_matrix'])
        axes=C[:3,:3];eye=C[:3,3];q=(world-eye)@axes*scale
        xy=np.stack([384+q[:,0],384-q[:,1]],axis=1)
        # Resolve actual occupied root positions in two-pixel bins. Do not
        # extrapolate a depth map into the sky or onto the rider's neck.
        ij=np.rint(xy/2).astype(int);ok=(ij[:,0]>=0)&(ij[:,0]<384)&(ij[:,1]>=0)&(ij[:,1]<384)
        cell=ij[ok,1]*384+ij[ok,0];zz=q[ok,2]
        order=np.lexsort((zz,cell));ids,start,count=np.unique(cell[order],return_index=True,return_counts=True)
        Z=np.full((384,384),np.nan);Z.flat[ids]=zz[order[start+np.rint(.81*(count-1)).astype(int)]]
        total=0
        for guide,opt in zip(d['paths'],d['opts']):
            if int(opt[0])!=view:continue
            line=guide.astype(float).copy()
            if view==1:line+=np.array([145,59])
            # Keep loose ends away from the approved lip and cheek roots.
            if line[:,-1].mean()<479 or np.any(line[:,1]<445):continue
            px,py=line[0];ix=int(np.clip(round(px/2),8,375));iy=int(np.clip(round(py/2),8,375))
            part=Z[iy-7:iy+8,ix-7:ix+8];yy,xx=np.where(np.isfinite(part))
            if not len(xx):continue
            dx=2*(xx+ix-7)-px;dy=2*(yy+iy-7)-py
            distance=np.hypot(dx,dy);nearest=distance.argmin()
            if distance[nearest]>9:continue
            shift=np.array([dx[nearest],dy[nearest]])
            taper=(1-t)**1.3;line+=shift[None,:]*taper[:,None]
            near=distance<max(3.5,np.min(distance)+2.4)
            z0=np.median(part[yy[near],xx[near]])
            arc=np.linalg.norm(line-line[0],axis=1)
            dz=-4.0+4.2*np.sin(t*np.pi)-.27*arc+np.sin(t*4.7+rng.uniform(0,3))*1.5
            if opt[3]>5:dz-=4*t*t
            grad=np.gradient(line,axis=0);grad/=np.maximum(.2,np.linalg.norm(grad,axis=1))[:,None]
            lateral=np.stack([-grad[:,1],grad[:,0]],axis=1)
            for mir in ([1,-1] if view else [1]):
                for _ in range(rng.integers(2,6)):
                    phase=rng.uniform(0,6.28)
                    loc2=line+lateral*(rng.normal(0,.24)+rng.uniform(.15,.70)*np.sin(phase+t*4.6))[:,None]
                    z=z0+dz+rng.uniform(-2.2,2.0)+.7*np.cos(phase+t*4.6)
                    raw=np.stack([loc2[:,0]-384,384-loc2[:,1],z],axis=1)
                    v=(eye+raw@axes.T/scale-H[:3,3])@np.linalg.inv(H[:3,:3]).T
                    v[:,0]*=mir
                    sp=c.splines.new('POLY');sp.points.add(len(t)-1)
                    sp.points.foreach_set('co',np.column_stack([v,np.ones(len(t))]).astype('f').ravel())
                    rad=rng.uniform(.65,1.05)*np.clip(opt[2],.64,1.24)*(.58+.42*np.sin(t*np.pi))*(1-.97*t**3)
                    sp.points.foreach_set('radius',rad.astype('f'))
                    sp.material_index=int(np.clip(round(opt[1]/16+rng.normal(-.5,.8)),0,4));total+=1
        by.append(total)
    return {'positive_edge_fibres_by_projection':by}
