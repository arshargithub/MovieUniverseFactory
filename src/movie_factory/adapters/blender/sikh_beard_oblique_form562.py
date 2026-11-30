"""Use the portrait as a third silhouette measurement between the frontal and profile studies."""
import json
import numpy as np

def ease(x):
    t=np.clip(x,0,1);return t*t*(3-2*t)

def correct(bpy,head,root,geo):
    H=np.asarray(head.matrix_world);scale=768/(3.82*1.15)
    cam=np.asarray(json.loads((root/'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-left/frames.json').read_text())['frames'][0]['camera_matrix'])
    # Dense edge of the eye/nose-registered approved painting, leaving space
    # for fine hairs outside it. At the last few rows the dark jacket makes
    # the rear edge ambiguous, so reduce its influence.
    rows=[460,480,500,520,540,560,580,600,620,640,652,664,680]
    rear=[280,288,290,298,306,316,330,342,357,375,389,407,430]
    fore=[521,525,529,537,542,544,544,536,529,517,509,493,470]
    touched=0
    for ob in list(bpy.context.scene.objects):
        if ob.hide_render or ob.type not in ('MESH','CURVE') or not ob.name.startswith('Beard |'):continue
        if any(s in ob.name for s in ('follicle','short cheek','near cheek traced')):continue
        pts,counts=geo.surface(ob);T=np.asarray(ob.matrix_world)
        w=pts[:,:3]@T[:3,:3].T+T[:3,3];orig=(w-H[:3,3])@np.linalg.inv(H[:3,:3]).T
        v=orig.copy()
        # Soften the two viewing planes independently. The native width and
        # depth survive at each cardinal direction wherever the portrait agrees.
        for mirror in [1,-1]:
            v[:,0]*=mirror;w=v@H[:3,:3].T+H[:3,3]
            q=(w-cam[:3,3])@cam[:3,:3]*scale;x=384+q[:,0];y=384-q[:,1]
            left=np.interp(y,rows,rear);right=np.interp(y,rows,fore)
            eligible=ease((y-476)/67)*ease((688-y)/18)
            # A continuously differentiable displacement stays rounded. Never
            # force all fur on to the same cutting plane.
            dleft=np.logaddexp(0,(left-x+3)/5)*5
            dright=np.logaddexp(0,(x-right+1)/5)*5
            dl=eligible*np.minimum(22,dleft*.65);dr=eligible*np.minimum(18,dright*.65)
            # Part of the correction is upward along the shorter rear jaw,
            # giving the beard a taper from sideburn toward the chin.
            delta=(dl-dr)[:,None]*cam[:3,0]+(.57*dl+.15*dr)[:,None]*cam[:3,1]
            v+=delta@np.linalg.inv(H[:3,:3]).T/scale
            v[:,0]*=mirror
        diff=(v-orig)@H[:3,:3].T
        touched+=int(np.sum(np.linalg.norm(diff,axis=1)*scale>2))
        pts[:,:3]+=diff@np.linalg.inv(T[:3,:3]).T;geo.assign(ob,pts,counts)
    sparse=bpy.data.objects['Beard | loose uneven cheek ends']
    # Keep the source outline breathable. The clinical closeup exposed rows
    # from too many adjacent filaments occupying the same narrow side plane.
    sparse.data.bevel_depth*=.57
    F=np.asarray(json.loads((root/'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-front/frames.json').read_text())['frames'][0]['camera_matrix'])
    T=np.asarray(sparse.matrix_world)
    for j,sp in enumerate(sparse.data.splines):
        end=np.array(sp.points[-1].co[:3])@T[:3,:3].T+T[:3,3]
        y=384-(end-F[:3,3])@F[:3,1]*scale
        if y<524 or (j*7919+13)%103<83:
            sp.points.foreach_set('radius',np.zeros(len(sp.points),'f'))
    return {'third_silhouette_points_over_2px':touched,'lateral_strays':'Only scattered ends below the projecting cheek remain'}
