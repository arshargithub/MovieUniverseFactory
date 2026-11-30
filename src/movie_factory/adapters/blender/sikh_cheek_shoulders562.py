"""Correct actual excess volume at the sides of the mouth, preserving stubble roots."""
import json
import numpy as np

def ease(x):
    t=np.clip(x,0,1)
    return t*t*(3-2*t)

def fit(bpy,root,geo):
    cam=np.array(json.loads((root/'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-front/frames.json').read_text())['frames'][0]['camera_matrix'])
    scale=768/(3.82*1.15)
    rows=[412,429,441,454,466,480,495,510,523,541,557,577,595]
    # Source and ID plate share an eye/nostril registration. Use different
    # offsets on the two cheeks as the actual excess is mainly on screen right.
    r=[0,2,7,13,15,18,17,10,4,2,2,0,0]
    l=[0,0,0,0,0,1,3,3,3,3,3,0,0]
    changed=0
    for ob in bpy.context.scene.objects:
        if ob.hide_render or not ob.name.startswith('Beard |') or ob.type not in ('CURVE','MESH'):continue
        if any(s in ob.name for s in ('stubble','follicle','short cheek','near cheek traced')):continue
        pts,counts=geo.surface(ob);T=np.asarray(ob.matrix_world)
        w=pts[:,:3]@T[:3,:3].T+T[:3,3]
        p=(w-cam[:3,3])@cam[:3,:3]*scale
        x,y=384+p[:,0],384-p[:,1]
        outer=ease((abs(x-382)-69)/63)
        delta=outer*np.where(x>382,-np.interp(y,rows,r),np.interp(y,rows,l))
        # Lower groups have a little two-axis fall over the angle of the jaw.
        # Keep hairs at the lip, under the jaw and on the temple in place.
        depth=outer*ease((y-446)/37)*ease((563-y)/60)*3.5
        shift=(delta[:,None]*cam[:3,0]-depth[:,None]*cam[:3,2])/scale
        pts[:,:3]+=shift@np.linalg.inv(T[:3,:3]).T
        geo.assign(ob,pts,counts);changed+=int(np.sum(abs(delta)>1))
    return {'side_volume_points_over_one_px':changed,'largest_right_displacement_px':18}

def tips(bpy,head,root,h,geo):
    """Plant a sparse successor to the photographed free hairs on the native turning cheek."""
    archive=root/'results/sikh562-groom/cheek-free-ends.npz'
    h.checked(archive,'de5a2338d81c817f40f27b3e1c551c72728852e659fb7b4c2eda3d36f40eb42a')
    guide=np.load(archive,allow_pickle=False)
    cam=np.array(json.loads((root/'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-front/frames.json').read_text())['frames'][0]['camera_matrix'])
    scale=768/(3.82*1.15);basis=cam[:3,:3];eye=cam[:3,3];H=np.array(head.matrix_world)
    zmap=np.full((118,174),-np.inf)
    for ob in bpy.context.scene.objects:
        if ob.hide_render or ob.type not in ('CURVE','MESH') or not ob.name.startswith('Beard |'):continue
        pts,_=geo.surface(ob);T=np.asarray(ob.matrix_world)
        q=(pts[:,:3]@T[:3,:3].T+T[:3,3]-eye)@basis*scale
        i=np.rint((384+q[:,0]-210)/2).astype(int);j=np.rint((384-q[:,1]-395)/2).astype(int)
        ok=(i>=0)&(i<174)&(j>=0)&(j<118)
        np.maximum.at(zmap,(j[ok],i[ok]),q[ok,2])
    for j,row in enumerate(zmap):
        ok=np.isfinite(row)
        if ok.any():row[:]=np.interp(np.arange(len(row)),np.where(ok)[0],row[ok])
        elif j:row[:]=zmap[j-1]
    for j in reversed(range(len(zmap)-1)):
        if not np.isfinite(zmap[j]).all():zmap[j]=zmap[j+1]
    for _ in range(5):
        p=np.pad(zmap,1,mode='edge');zmap=(4*zmap+p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:])/8
    rng=np.random.default_rng(210562)
    c=bpy.data.curves.new('Temple | soft turns into free lateral hair','CURVE');c.dimensions='3D';c.bevel_depth=.0021;c.bevel_resolution=0
    obj=bpy.data.objects.new('Beard | loose uneven cheek ends',c);bpy.context.scene.collection.objects.link(obj);obj.parent=head
    for v in [.009,.017,.030,.048,.073]:
        m=bpy.data.materials.new('Cheek edges | umber fibre');m.use_nodes=True
        bs=m.node_tree.nodes['Principled BSDF'];bs.inputs['Base Color'].default_value=(v,.82*v,.68*v,1)
        bs.inputs['Roughness'].default_value=.74;bs.inputs['Specular IOR Level'].default_value=.16;c.materials.append(m)
    for path,l,sg in zip(guide['path'],guide['tone'],guide['sign']):
        x,y=path.T;t=np.linspace(0,1,len(x))
        i=np.clip(np.rint((x-sg*6-210)/2).astype(int),0,173);j=np.clip(np.rint((y-395)/2).astype(int),0,117)
        z=zmap[j,i]-rng.uniform(3,23)+rng.uniform(0,8)*np.sin(np.pi*t)
        x=x-sg*8*(1-ease(t/.67))
        for k in range(rng.integers(2,4)):
            phase=rng.uniform(0,6);co=np.column_stack([x-384+.85*np.sin(phase+5*t),384-y,z+.9*np.cos(phase+5*t)])
            loc=(eye+co@basis.T/scale-H[:3,3])@np.linalg.inv(H[:3,:3]).T
            sp=c.splines.new('POLY');sp.points.add(len(t)-1);sp.points.foreach_set('co',np.column_stack([loc,np.ones(len(t))]).astype('f').ravel())
            sp.points.foreach_set('radius',(rng.uniform(.55,1.15)*(.34+.66*ease(t/.17))*(1-.97*ease((t-.53)/.47))).astype('f'))
            sp.material_index=int(np.clip(round((l-9)/12+rng.normal(0,.9)),0,4))
    return {'lateral_free_end_hairs':len(c.splines)}
