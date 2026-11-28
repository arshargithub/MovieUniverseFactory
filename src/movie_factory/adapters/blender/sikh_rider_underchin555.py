"""Add lower beard depth behind the chin without advancing the cheek or lip."""
import numpy as np


def ramp(x):
    t=np.clip(x,0,1)
    return t*t*(3-2*t)


def hang(points):
    p=points.copy()
    x,y,z=points.T
    lower=ramp((-.68-z)/.51)
    rear=ramp((y+1.10)/.69)
    # The hem carried by the rear jaw needs to descend too. Moving only the
    # forward locks leaves a hanging point in a true lateral camera.
    p[:,1]+=lower*(-.061+.332*rear)
    p[:,2]-=lower*.24*ramp((y+1.05)/.56)
    p[:,2]+=.062*ramp((-1.49-z)/.22)*(1-rear)
    p[:,0]*=1+.047*lower
    angle=np.arctan2(x,-y-.63)
    mass=lower*(.026*np.sin(9*angle+5.3*z+.7*np.sin(3*angle))+
                .010*np.sin(15*angle-6*z))
    p[:,0]+=mass*np.sin(angle)
    p[:,1]-=mass*np.cos(angle)
    # Shape the section beneath the jaw. Rear locks turn forward as they
    # descend. Keep the front relatively straight and leave the lip untouched.
    h=p[:,2].copy()
    rear_weight=ramp((p[:,1]+1.14)/.88)
    turn=np.interp(-h,[.58,.74,.90,1.05,1.19,1.31,1.43,1.55,1.74],
                      [0,.026,.065,.104,.154,.222,.322,.431,.475])
    leading=.125*ramp((-.60-h)/.55)
    p[:,1]-=lower*(leading*(1-rear_weight)+.54*turn*rear_weight)
    # The frontal strands descend furthest; the underside rises gently
    # toward the throat, breaking the horizontal shelf in the lateral view.
    p[:,2]+=lower*ramp((-1.22-h)/.50)*(.009+.010*rear_weight)
    # The longest groups at the front finished below the side study. Roll
    # those tips inward and upward, leaving a full lower course behind them.
    tip=np.maximum(-1.24-p[:,2],0.)
    fringe=.014*np.sin(11*angle+.6*np.sin(5*angle))
    p[:,2]+=tip*(.28-.18*rear_weight)+ramp(tip/.30)*fringe
    p[:,1]-=.048*lower*(1-rear_weight)
    return p


def broaden(bpy,head,geometry):
    layers=[]
    for ob in bpy.context.scene.objects:
        if ob.name.startswith('Beard |') and not ob.hide_render and ob.type in ('CURVE','MESH'):
            pts,counts=geometry.surface(ob)
            transform=np.array(head.matrix_world.inverted_safe()@ob.matrix_world)
            inv=np.linalg.inv(transform)
            before=pts[:,:3]@transform[:3,:3].T+transform[:3,3]
            after=hang(before)
            if not np.array_equal(before[before[:,2]>=-.68],after[before[:,2]>=-.68]):
                raise ValueError('Upper beard attachment changed')
            edited=np.any(before!=after,axis=1)
            pts[edited,:3]=after[edited]@inv[:3,:3].T+inv[:3,3]
            geometry.assign(ob,pts,counts)
            layers.append((before,after))
    before=np.concatenate([a for a,_ in layers]);after=np.concatenate([b for _,b in layers])
    bands=[]
    for z in (-.70,-.95,-1.2,-1.45,-1.58):
        band={}
        for k,points in [('before',before),('after',after)]:
            sample=points[np.abs(points[:,2]-z)<.035]
            q=np.quantile(sample[:,1],[.01,.99])
            band[k+'_depth']=float(q[1]-q[0]);band[k+'_y']=float(q[0])
            band[k+'_half_width']=float(np.quantile(np.abs(sample[:,0]),.99))
        bands.append(dict(z=z,**band))
    # Compare equivalent parts of each fall if the tip height changes.
    # Absolute sections are also retained in the proof for the cloth fitting.
    fractions=[]
    for fraction in (.54,.72,.85):
        row={'fraction_from_cheek':fraction}
        for label,points in [('before',before),('after',after)]:
            bottom=np.quantile(points[:,2],.002)
            height=-.68+fraction*(bottom+.68)
            sample=points[np.abs(points[:,2]-height)<.035,1]
            lo,hi=np.quantile(sample,[.01,.99])
            row[label+'_depth']=float(hi-lo)
            row[label+'_height']=float(height)
        fractions.append(row)
    if not all(row['after_depth']>row['before_depth']+.12 for row in fractions):
        raise ValueError('Lower beard has insufficient depth: '+str(fractions))
    return dict(beard_profiles=bands,beard_relative_profiles=fractions,
                protected_skin=True,moustache_untouched=True)
