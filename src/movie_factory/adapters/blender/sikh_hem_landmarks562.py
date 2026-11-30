"""Refit only the visible lower edge after adding volume and stagger its free hair groups."""
import json
import numpy as np

def ease(x):
    x=np.clip(x,0,1);return x*x*(3-2*x)

def fit(bpy,root,h,geo):
    p=root/'results/sikh562-groom/hem-target.npz'
    h.checked(p,'528e5de01d43db6dc11122ca4508214a0ebebf6e498892bedb96f9435bec8351')
    d=np.load(p,allow_pickle=False);r=d['rows'];e=d['edges'];delta=d['offsets']
    record=root/'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-front/frames.json'
    h.checked(record,'f0d176f1a8c3409e3deedbe7960d74160ff860ff711fbdf5a02538ce7f280ec5')
    pose=np.asarray(json.loads(record.read_text())['frames'][0]['camera_matrix'])
    basis,origin=pose[:3,:3],pose[:3,3];scale=768/(3.82*1.15);affected=0
    for ob in bpy.context.scene.objects:
        if ob.hide_render or not ob.name.startswith('Beard |') or ob.type not in ('MESH','CURVE'):continue
        pts,counts=geo.surface(ob);mat=np.asarray(ob.matrix_world)
        pix=(pts[:,:3]@mat[:3,:3].T+mat[:3,3]-origin)@basis*scale
        x=384+pix[:,0];y=384-pix[:,1]
        l=np.interp(y,r,e[:,0]);horiz=np.interp(y,r,e[:,1]);c=(l+horiz)*.5
        k=np.where(x<c,np.interp(y,r,delta[:,0]),np.interp(y,r,delta[:,1]))
        w=ease(np.abs(x-c)/np.maximum(17,(horiz-l)*.5))*(y>r[0])
        dx=k*w
        # Root-coordinate variation gives neighbours genuinely different ends.
        # Move the supporting bed slightly inside the fringe it supports.
        up=4.5 if counts is None else np.clip(3.5+6.0*np.sin(x*.089+pix[:,2]*.022)+3.2*np.sin(x*.148-pix[:,2]*.043),-3.5,12)
        up=up*ease((y-633)/52)
        world=(dx[:,None]*basis[:,0]+up[:,None]*basis[:,1])/scale
        pts[:,:3]+=world@np.linalg.inv(mat[:3,:3]).T;geo.assign(ob,pts,counts)
        affected+=int(np.count_nonzero((abs(dx)+abs(up))>1))
    return dict(hem_landmarks562=True,adjusted_points=affected)
