"""Fill the lower sides of the reviewed beard while retaining its actual moustache."""
from hashlib import sha256
import json
import numpy as np


def fit(root,parent,h,geom,proof):
    import bpy
    previous=root/'.runtime/factory-native/sikh552-rider-face-turban-c297-twirlreliefbasegatherfringelocksgrainarcbend567-dress/scene.blend'
    h.checked(parent,'d150e5014ab8ce96a8ae0d302e1fd6a04f6f0df8a15e6601d6c3efbde10f026a')
    h.checked(previous,'8a435dd1db131911bc6c4d7598c17ac2e28b2de65a97188fe6a57e20e193ef10')
    def camera(k):
        path=previous.parent.parent/(previous.parent.name[:-5]+k)/'frames.json'
        return np.array(json.loads(path.read_text())['frames'][0]['camera_matrix'])
    f,s=camera('front'),camera('profile');scale=768/(3.82*1.15)
    axes=np.stack((f[:3,0],-f[:3,1],s[:3,0]))
    inv_axes=np.linalg.inv(axes.T)
    def smooth(data):
        x=np.clip(data,0.,1.)
        return x*x*(3.-2.*x)
    def moustache():
        digest=sha256()
        for o in sorted(bpy.context.scene.objects,key=lambda ob:ob.name):
            if not o.hide_render and o.name.startswith('Moustache |') and o.type in ('MESH','CURVE'):
                p,n=geom.surface(o)
                digest.update(o.name.encode());digest.update(p.tobytes());digest.update(np.array(o.matrix_world).tobytes())
                if n is not None:digest.update(n.tobytes())
        return digest.hexdigest()
    frozen=moustache();count=0
    for o in bpy.context.scene.objects:
        if o.hide_render or not o.name.startswith('Beard |') or o.type not in ('MESH','CURVE'):continue
        pts,counts=geom.surface(o)
        m=np.array(o.matrix_world);im=np.linalg.inv(m)
        world=pts[:,:3]@m[:3,:3].T+m[:3,3]
        q=(world-f[:3,3])@f[:3,:3]*scale
        side=(world-s[:3,3])@s[:3,:3]*scale
        x=384+q[:,0];y=384-q[:,1]
        sx=384+side[:,0]-145;sy=384-side[:,1]-59
        weight=smooth((y-540.)/58.)
        width=.238*np.exp(-((y-638.)/48.)**2)+.045*(1.-smooth((y-657.)/30.))
        dx=weight*((x-378.)*width+4.6*smooth((y-564.)/64.))
        # Lower the lateral locks as one continuous fall; trim the foremost
        # isolated ends so the bottom reads as two adjoining rounded lobes.
        flank=smooth((abs(x-380.)-13.)/82.)
        dy=weight*(6.8*flank*np.exp(-((y-632.)/58.)**2)-6.6*smooth((y-664.)/31.))
        # The near edge cashes out at the chin. Fullness belongs mostly to
        # the underside facing the throat, where the previous slope cut in.
        rear=smooth((sx-48.)/105.)
        depth=weight*(smooth((sy-480.)/75.)*(1.2+13.8*rear)+8.0*smooth((sy-578.)/46.))
        dy+=weight*3.7*rear*np.exp(-((sy-562.)/47.)**2)
        offset=np.column_stack((dx,dy,depth))@inv_axes/scale
        changed=weight>0
        if not np.any(changed):continue
        world[changed]+=offset[changed]
        pts[changed,:3]=world[changed]@im[:3,:3].T+im[:3,3]
        geom.assign(o,pts,counts);count+=int(changed.sum())
    assert count>1000 and moustache()==frozen
    proof.update(lower_side_volume_points=count,moustache_geometry_sha256=frozen,lower_fit_control_sha256='8a435dd1db131911bc6c4d7598c17ac2e28b2de65a97188fe6a57e20e193ef10')
    return count
