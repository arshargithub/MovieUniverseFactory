"""Apply a registered frontal contour correction in the native groom's 3D space."""
import json
import numpy as np


def narrow(bpy,root,h,geometry,amount=1.0):
    field_file=root/'results/sikh558-silhouette/width-field.json'
    h.checked(field_file,'c85fe6960e2ef9dd241e453df911154664f767e2e4bd31b2173cc43c6e212a37')
    knots=np.array(json.loads(field_file.read_text()))
    camera_file=root/'.runtime/factory-native/sikh552-rider-face-turban-c166-skinroots166-front/frames.json'
    h.checked(camera_file,'e00aaa9886b4c6ab8a5e3404dc5b269be58591dbb0135df22f35ee0bc4a4dd7b')
    camera=np.array(json.loads(camera_file.read_text())['frames'][0]['camera_matrix'])
    scale=768/(3.82*1.15)
    moved={}
    for ob in bpy.context.scene.objects:
        if ob.hide_render or not ob.name.startswith('Beard |') or ob.type not in ('MESH','CURVE'):
            continue
        points,counts=geometry.surface(ob)
        transform=np.array(ob.matrix_world);p=points[:,:3]@transform[:3,:3].T+transform[:3,3]
        v=(p-camera[:3,3])@camera[:3,:3];x=384+scale*v[:,0];y=384-scale*v[:,1]
        left,right,in_l,in_r=[np.interp(y,knots[:,0],c) for c in knots[:,1:].T]
        center=(left+right)/2
        side=np.where(x<center,(center-x)/(center-left),(x-center)/(right-center))
        # Protect the mouth and central locks. All cover layers share one
        # displacement so the correction cannot uncover an older wide envelope.
        w=np.clip((side-.38)/.62,0,1);w=w*w*(3-2*w)
        dx=amount*w*np.where(x<center,in_l,-in_r)
        mask=abs(dx)>.005
        if not np.any(mask):continue
        local_axis=np.linalg.solve(transform[:3,:3],camera[:3,0])/scale
        points[mask,:3]+=dx[mask,None]*local_axis
        geometry.assign(ob,points,counts);moved[ob.name]=int(mask.sum())
    return dict(reference_volume=True,registered_beard_width=True,layers=moved,max_native_height_change=0)
