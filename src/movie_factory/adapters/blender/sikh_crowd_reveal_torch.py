"""Balance painted fill under the actual torch and soften the roots of the new whiskers."""
import numpy as np


def apply(bpy,scene):
    stats={}
    frame=scene.frame_current;scene.frame_set(458)
    face=scene.objects['Lit guard face 8']
    eyes=sorted((o for o in face.parent.children if o.name.startswith('Guard sclera')),key=lambda o:o.location.x)
    span=eyes[1].location.x-eyes[0].location.x
    for ob,scale in [(face,(1.10,.46,.23)),(scene.objects['Guard 8 registered dimensional portrait'],(.68,.58,.56))]:
        me=ob.data
        if me.users!=1:raise ValueError('Expected an actor-specific coloured surface')
        colours=me.color_attributes['Low frequency registered face']
        mask=me.attributes['Portrait front coverage']
        n=len(me.vertices)
        values=np.empty((n,4),np.float32);colours.data.foreach_get('color',values.ravel())
        values[:,:3]*=np.array(scale,dtype=np.float32)
        colours.data.foreach_set('color',values.ravel())
        a=np.empty(n,np.float32);mask.data.foreach_get('value',a)
        verts=np.empty((n,3),'f');me.vertices.foreach_get('co',verts.ravel())
        if ob==face:
            # The warm moving lip already exists in the native skin. Painting
            # more light across this narrow border reads like a separate mouth.
            lip=np.exp(-((verts[:,0]/(.50*span))**4)-(((verts[:,2]+.042)/.014)**4))
            a*=1-.93*lip
        else:
            a*=.79
        mask.data.foreach_set('value',a)
        me.update()
        stats[ob.name]=int((a>.04).sum())
    hair=scene.objects['Guard 8 rooted tapered moustache']
    for sp in hair.data.splines:
        if len(sp.points)!=8:raise ValueError('Unexpected trimmed fibre topology')
        for j,fac in enumerate((.04,.27,.61,.92)):
            sp.points[j].radius*=fac
    scene.frame_set(frame)
    return dict(actor=8,surfaces=stats,soft_roots=len(hair.data.splines))
