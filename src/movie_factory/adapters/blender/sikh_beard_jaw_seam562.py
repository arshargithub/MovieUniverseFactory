"""Return the rear cheek attachment to its intact state before the frontal width adjustment."""
import json
import numpy as np

def ease(x):
    t=np.clip(x,0,1);return t*t*(3-2*t)

def fit(bpy,root,geo):
    F,S=[np.array(json.loads((root/f'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-{p}/frames.json').read_text())['frames'][0]['camera_matrix']) for p in ('front','profile')]
    rows=[412,429,441,454,466,480,495,510,523,541,557,577,595]
    R=[0,2,7,13,15,18,17,10,4,2,2,0,0];L=[0,0,0,0,0,1,3,3,3,3,3,0,0]
    scale=768/(3.82*1.15);count=0
    for ob in bpy.context.scene.objects:
        if ob.hide_render or ob.type not in ('MESH','CURVE') or not ob.name.startswith('Beard |'):continue
        if any(k in ob.name for k in ('stubble','follicle','short cheek','near cheek traced','loose uneven cheek ends')):continue
        pts,cnt=geo.surface(ob);T=np.asarray(ob.matrix_world)
        w=pts[:,:3]@T[:3,:3].T+T[:3,3]
        proj=(w-F[:3,3])@F[:3,:3]*scale
        now=384+proj[:,0];y=384-proj[:,1]
        s=239+(w-S[:3,3])@S[:3,0]*scale
        # The small notch lies at the back of the cheek, well behind the
        # visible frontal moustache shoulders. Keep the anterior fit.
        region=ease((s-177)/23)*ease((y-406)/29)*ease((537-y)/29)
        x=now.copy()
        for _ in range(7):
            outer=ease((abs(x-382)-69)/63)
            dx=outer*np.where(x>382,-np.interp(y,rows,R),np.interp(y,rows,L))
            x=now-dx
        depth=outer*ease((y-446)/37)*ease((563-y)/60)*3.5
        delta=region[:,None]*((x-now)[:,None]*F[:3,0]+depth[:,None]*F[:3,2])/scale
        pts[:,:3]+=delta@np.linalg.inv(T[:3,:3]).T;geo.assign(ob,pts,cnt)
        count+=int(np.sum(np.linalg.norm(delta,axis=1)*scale>1))
    return {'posterior_attachment_reseated':count}
