"""Comb the upper sideburn growth around the fitted ear rather than through its lobe."""
import numpy as np

def smooth(x):
    t=np.clip(x,0.,1.)
    return t*t*(3.-2.*t)

def comb(xyz):
    # True lateral registration of the inner ear and lobe on the fitted actor.
    angle=np.deg2rad(-107.);tilt=np.arctan(.05/3);scale=768/(2.15*1.15)
    x,y,z=xyz.T;dx=-np.abs(x)+.83;dy=y-.055
    u=384+scale*(dx*np.cos(angle)+dy*np.sin(angle))
    v=384-scale*((z+.19)*np.cos(tilt)-(dx*np.sin(angle)-dy*np.cos(angle))*np.sin(tilt))
    # The sideburn remains longer toward the cheek and shorter immediately
    # below the descending helix. The lower jaw and lip are outside this fit.
    # Match the ear's curved footprint. The hair is permitted immediately
    # below the lobule and on the anterior cheek. Removing a rectangular
    # band here creates a hairless shelf in the actual opposite profile.
    mid=np.interp(v,[195,208,225,245,267,290,316,343,361,375,384],
                     [380,384,381,381,379,386,390,400,410,411,411])
    half=np.interp(v,[195,208,225,245,267,290,316,343,361,375,384],
                      [0,14,30,36,37,33,29,24,17,6,0])
    dist=np.abs(u-mid)-half
    feather=smooth((15-dist)/15)*smooth((v-190)/13)*smooth((385-v)/13)
    dv=.50*feather*smooth((abs(x)-.39)/.14)
    out=xyz.copy();out[:,0]-=np.sign(x)*dv
    return out,dv

def groom(bpy,head,root,parent,h):
    from mathutils import Vector
    import json
    h.checked(parent,'5b48facffd04188ef3cf424582c30b89e9babfde95551b498cdafd57187814ea')
    changed={};affected=0
    for ob in bpy.context.scene.objects:
        if ob.hide_render or not ob.name.startswith(('Beard |','Moustache |')):continue
        # These production hair objects inherit the head's coordinate system.
        local=head.matrix_world.inverted_safe()@ob.matrix_world
        mat=np.array(local);inv=np.linalg.inv(mat)
        sources=[(ob.data.vertices,3)] if ob.type=='MESH' else [(s.points,4) for s in ob.data.splines] if ob.type=='CURVE' else []
        ct=0
        for data,n in sources:
            v=np.empty(len(data)*n,'f');data.foreach_get('co',v);v=v.reshape(-1,n)
            p=v[:,:3]@mat[:3,:3].T+mat[:3,3];out,d=comb(p)
            mask=d>.001
            if mask.any():
                ct+=int(mask.sum());v[mask,:3]=out[mask]@inv[:3,:3].T+inv[:3,3];data.foreach_set('co',v.ravel())
        if ct:
            if ob.type=='MESH':ob.data.update()
            changed[ob.name]=ct;affected+=ct
    if not affected:raise ValueError('NO_HAIR_CROSSED_THE_EAR')
    old=json.loads((parent.parent/'patch-evidence.json').read_text())
    return dict(beard_profiles=old['beard_profiles'],ear_growth_adjustments=changed,cleared_chin_source=h.BEARD if hasattr(h,'BEARD') else parent.name)
