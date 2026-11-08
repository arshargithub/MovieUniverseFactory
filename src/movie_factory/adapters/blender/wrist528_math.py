"""C1 wrist-heel bending, exact identity on the protected distal fist.

This is a geometric hypothesis. Positive Jacobians do not qualify anatomy.
"""
import numpy as np


def pose_roundoff_limit(points):
    """Four native f32 coordinate increments; no anatomical error budget."""
    p=np.asarray(points,float)
    if not p.size or not np.isfinite(p).all():raise ValueError('WRIST528_ROUNDOFF_INPUT')
    value=max(1e-6,4*float(np.spacing(np.float32(np.max(np.abs(p))))))
    if value>1e-5:raise ValueError('WRIST528_ROUNDOFF_SCALE')
    return value


def outside_interface(points, hand_center, elbow, wrist):
    """Declared wrist plus lower-forearm skin envelope, in world metres.

    Bone poses remain independently frozen. This is a scope selector, not a
    perceptual tolerance; all selected-out body points still require identity.
    """
    p=np.asarray(points,float);h=np.asarray(hand_center,float);e=np.asarray(elbow,float);w=np.asarray(wrist,float)
    axis=w-e;length2=float(axis@axis)
    if length2<.01 or not np.isfinite(p).all():raise ValueError('WRIST528_INTERFACE_INPUT')
    u=np.clip((p-e)@axis/length2,0,1)
    d=np.linalg.norm(p-(e+u[:,None]*axis),axis=1)
    return (np.linalg.norm(p-h,axis=1)>.20)&(d>.075)


def bend(vertices, cap, normal, toward, *, angle_degrees=45., length=.055):
    v=np.asarray(vertices,float);c=np.asarray(cap,float);n=np.asarray(normal,float);n=n/np.linalg.norm(n)
    t=np.asarray(toward,float);t=t/np.linalg.norm(t)
    if v.ndim!=2 or v.shape[1]!=3 or not np.isfinite(v).all() or not 0<=angle_degrees<=50 or not .045<=length<=.065:
        raise ValueError('WRIST528_BEND_INPUT')
    theta=min(np.radians(angle_degrees),float(np.arccos(np.clip(n@t,-1,1))))
    b=t-n*(n@t)
    if np.linalg.norm(b)<1e-8 or theta<1e-9:
        return v.copy(),dict(minimum_jacobian=1.,max_displacement_m=0.,protected=len(v),affected=0)
    b/=np.linalg.norm(b);a=np.cross(n,b);origin=c-length*n
    depth=-(v-c)@n;s=(v-origin)@n;active=s>0
    radial=v-origin-s[:,None]*n;pb=radial@b;pa=radial@a
    angle=theta*(s/length)**2
    # Eight-point Gauss-Legendre integrates the smooth centreline accurately.
    x,w=np.polynomial.legendre.leggauss(8);u=s[:,None]*(x[None,:]+1)/2
    phase=theta*(u/length)**2
    cn=s/2*(np.cos(phase)@w);cb=s/2*(np.sin(phase)@w)
    mapped=origin+cn[:,None]*n+cb[:,None]*b+pa[:,None]*a+pb[:,None]*(np.cos(angle)[:,None]*b-np.sin(angle)[:,None]*n)
    out=v.copy();out[active]=mapped[active]
    jac=1-2*theta*s/length**2*pb
    delta=np.linalg.norm(out-v,axis=1)
    result=dict(minimum_jacobian=float(jac[active].min()) if active.any() else 1.,
                max_displacement_m=float(delta.max()),protected=int((~active).sum()),affected=int(active.sum()),
                protected_max_displacement_m=float(delta[~active].max()) if (~active).any() else 0.,
                length_m=length,angle_degrees=float(np.degrees(theta)),cap=c.tolist(),
                normal=n.tolist(),toward=t.tolist())
    if result['minimum_jacobian']<.02 or result['max_displacement_m']>.04 or not np.isfinite(out).all():
        raise ValueError('WRIST528_BEND_FOLD '+str(result))
    return out,result
