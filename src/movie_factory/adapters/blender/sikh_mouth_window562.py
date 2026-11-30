"""Seat the moustache around the fitted vermilion, using the registered frontal target."""
import json
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def ease(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)


def fit(bpy,head,root,h,geometry,depth_factor=.44,opening=1.0,wings_only=False,sweep=False):
    rec=root/'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-front/frames.json'
    h.checked(rec,'f0d176f1a8c3409e3deedbe7960d74160ff860ff711fbdf5a02538ce7f280ec5')
    cam=np.asarray(json.loads(rec.read_text())['frames'][0]['camera_matrix']);basis,origin=cam[:3,:3],cam[:3,3]
    pixels=768/(3.82*1.15)
    H=np.asarray(head.matrix_world);inv=np.linalg.inv(H)
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    ray=Vector(inv[:3,:3]@(-basis[:,2])).normalized()
    X=np.arange(286,481,2);Y=np.arange(390,510,2);skin_depth=np.zeros((len(Y),len(X)))
    for j,y in enumerate(Y):
        for i,x in enumerate(X):
            world=origin+((x-384)*basis[:,0]+(384-y)*basis[:,1])/pixels
            hit=skin.ray_cast(Vector(inv[:3,:3]@world+inv[:3,3]),ray,28)[0]
            if hit is None:raise ValueError('Expected the fitted face behind the mouth window')
            skin_depth[j,i]=(H[:3,:3]@np.asarray(hit)+H[:3,3]-origin)@basis[:,2]*pixels
    def skin_at(x,y):
        s=np.clip((x-X[0])/2,0,len(X)-1.01);t=np.clip((y-Y[0])/2,0,len(Y)-1.01)
        i=s.astype(int);j=t.astype(int);f=s-i;g=t-j
        return ((1-f)*((1-g)*skin_depth[j,i]+g*skin_depth[j+1,i])
                +f*((1-g)*skin_depth[j,i+1]+g*skin_depth[j+1,i+1]))
    touched={}
    for ob in bpy.context.scene.objects:
        if ob.hide_render or ob.type not in ('CURVE','MESH') or not ob.name.startswith(('Beard |','Moustache |')):continue
        pts,counts=geometry.surface(ob)
        mat=np.asarray(ob.matrix_world);imat=np.linalg.inv(mat)
        pos=pts[:,:3]@mat[:3,:3].T+mat[:3,3]
        projected=(pos-origin)@basis*pixels
        x=384+projected[:,0];y=384-projected[:,1];z=projected[:,2]
        dist=np.abs(x-381);upper_lip=ob.name.startswith('Moustache |')
        if upper_lip:
            # The study shows a central cleft, full wings and descending corners.
            # Take height out of the underside progressively; keep upper roots seated.
            raised=np.interp(dist,[0,5,13,26,40,55,74],[14,14,12,8.5,5.5,2.6,0])
            active=ease((y-418)/30)*ease((486-y)/21)*ease((79-dist)/15)
            dy=-opening*raised*active
            dx=np.sign(x-381)*2.8*active*ease(dist/10)
        else:
            # Uncover the middle of the lower lip without stripping the patch
            # from the chin. Only hair immediately below the actual mouth moves.
            active=ease((y-452)/15)*ease((497-y)/18)*ease((45-dist)/22)
            dy=6.2*active*opening**1.6;dx=np.zeros_like(x)
        if wings_only:
            if not upper_lip:continue
            # Keep the clearance at the philtrum. Tuck the lower inside edges
            # toward the lip and sweep them away from the middle of the mouth.
            weight=np.interp(dist,[0,6,15,25,34,48,65],[.2,.36,.78,1.,.8,.28,0.])
            dy=-3.5*weight*active
            dx=np.sign(x-381)*2.3*weight*active
        if sweep:
            if not upper_lip:continue
            # Both wings sweep down toward the outer beard. Part them laterally
            # at the mouth, retaining a small central overlap under the philtrum.
            offset=np.interp(dist,[0,5,15,26,37,49,60,79],[2.,1.,-2.7,-4.5,-3.2,3.,5.,0.])
            wing=ease((y-413)/32)*ease((495-y)/22)
            dy=offset*wing
            dx=np.sign(x-381)*np.interp(dist,[0,7,21,36,49,64,78],[0,2,6.5,8.5,6.5,2.,0.])*wing
        sel=np.flatnonzero((np.abs(dy)>.02)&(z>=skin_at(x,y)-12))
        if not len(sel):continue
        x0,y0,z0=x[sel],y[sel],z[sel]
        x1,y1=x0+dx[sel],y0+dy[sel]
        gap=z0-skin_at(x0,y0)
        if upper_lip:
            gap*=1-depth_factor*active[sel]*ease((68-dist[sel])/28)
        depth=skin_at(x1,y1)+gap
        new_world=origin+((x1-384)[:,None]*basis[:,0]+(384-y1)[:,None]*basis[:,1]+depth[:,None]*basis[:,2])/pixels
        pts[sel,:3]=new_world@imat[:3,:3].T+imat[:3,3]
        geometry.assign(ob,pts,counts);touched[ob.name]=len(sel)
    if not any(n.startswith('Moustache |') for n in touched):raise ValueError('No upper-lip groom changed')
    return dict(reference_volume=True,neighbors562=True,mouth_window562=True,affected=touched)
