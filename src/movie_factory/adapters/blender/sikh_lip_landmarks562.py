"""Protect the fitted vermilion silhouette measured in the same no-moustache camera."""
import json
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def ease(v):
    v=np.clip(v,0,1);return v*v*(3-2*v)

def fit(bpy,head,root,h,geometry,part,strength=1.):
    rec=root/'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-front/frames.json'
    h.checked(rec,'f0d176f1a8c3409e3deedbe7960d74160ff860ff711fbdf5a02538ce7f280ec5')
    cam=np.asarray(json.loads(rec.read_text())['frames'][0]['camera_matrix'])
    B,eye=cam[:3,:3],cam[:3,3];S=768/(3.82*1.15);H=np.asarray(head.matrix_world);inv=np.linalg.inv(H)
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    ray=Vector(inv[:3,:3]@(-B[:,2])).normalized();X=np.arange(292,474,2);Y=np.arange(400,499,2)
    depth=np.zeros((len(Y),len(X)))
    for j,y in enumerate(Y):
        for i,x in enumerate(X):
            w=eye+((x-384)*B[:,0]+(384-y)*B[:,1])/S
            hit=skin.ray_cast(Vector(inv[:3,:3]@w+inv[:3,3]),ray,28)[0]
            if hit is None:raise ValueError('Missing mouth skin')
            depth[j,i]=(H[:3,:3]@np.array(hit)+H[:3,3]-eye)@B[:,2]*S
    def skin_z(x,y):
        u=np.clip((x-X[0])/2,0,len(X)-1.01);v=np.clip((y-Y[0])/2,0,len(Y)-1.01)
        i=u.astype(int);j=v.astype(int);f=u-i;g=v-j
        return (1-f)*((1-g)*depth[j,i]+g*depth[j+1,i])+f*((1-g)*depth[j,i+1]+g*depth[j+1,i+1])
    xp=[307,321,333,342,350,360,370,376,382,389,398,407,417,427,435,444,460]
    # The unobscured upper lip appears first at each of these landmarks.
    # Leave the central bow visible and keep some overlap near the corners.
    lip=[477,469,461,452,448,443,440,438,440,438,440,444,448,455,462,471,479]
    guide=np.load(root/'results/sikh562-groom/wing-guide.npz',allow_pickle=False)
    touched={}
    for o in bpy.context.scene.objects:
        if o.hide_render or o.type not in ('CURVE','MESH') or not o.name.startswith(('Beard |','Moustache |')):continue
        pts,counts=geometry.surface(o);m=np.asarray(o.matrix_world);q=(pts[:,:3]@m[:3,:3].T+m[:3,3]-eye)@B*S
        x=384+q[:,0];y=384-q[:,1];z=q[:,2]
        is_wing=o.name.startswith('Moustache |')
        ok=(x>299)&(x<466)&(y>404)&(y<490)&(z>skin_z(x,y)-3)
        ix=np.flatnonzero(ok)
        if not len(ix):continue
        x,y,z=x[ix],y[ix],z[ix];target=np.interp(x,xp,lip)
        if not is_wing:
            # Two tiny groups remain visible at the bare corners in the
            # no-moustache control. Fade them into the genuine cheek junction.
            a=ease((np.abs(x-382)-37)/9)*ease((64-np.abs(x-382))/9)*ease((y-431)/8)*ease((470-y)/7)
            if np.any(a>.01):part.part_existing(bpy,o,a,ix,counts)
            continue
        hi=np.interp(x,np.arange(guide['top'].size)+286,guide['top']-3)
        lo=np.interp(x,np.arange(guide['bottom'].size)+286,guide['bottom']-3)
        across=ease((x-303)/23)*ease((463-x)/23)
        portion=ease((y-hi)/np.maximum(7,lo-hi))
        delta=strength*np.maximum(0,lo-target+2.2)*portion*across
        yy=y-delta
        gap=np.clip(z-skin_z(x,y),-.5,30.)
        seat=strength*across*(.39+.51*portion)
        zz=skin_z(x,yy)+gap*(1-seat)
        world=eye+((x-384)[:,None]*B[:,0]+(384-yy)[:,None]*B[:,1]+zz[:,None]*B[:,2])/S
        pts[ix,:3]=world@np.linalg.inv(m[:3,:3]).T+np.linalg.inv(m)[:3,3]
        geometry.assign(o,pts,counts)
        if o.type=='MESH':
            # Hair fibres cast their own shadows. The thin optical fill must
            # not cast a second sheet shadow across the exposed vermilion.
            o.visible_shadow=False
        touched[o.name]=len(ix)
    return dict(reference_volume=True,neighbors562=True,mouth_window562=True,fringe562=True,reference_wings562=True,lip_landmarks562=touched)
