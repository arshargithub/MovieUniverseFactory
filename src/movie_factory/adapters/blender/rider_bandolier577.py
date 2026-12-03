"""Cross sections of a leather strip under tension over the posed rider."""
import math
import numpy as np


def hull(points):
    """Convex perimeter of a two-dimensional cloth section."""
    def turn(o,a,b):
        return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    def side(rows):
        edge=[]
        for v in rows:
            while len(edge)>1 and turn(edge[-2],edge[-1],v)<=0:edge.pop()
            edge.append(v)
        return edge[:-1]
    points=sorted(set(map(tuple,points)))
    poly=np.array(side(points)+side(reversed(points)))
    if len(poly)<3:raise ValueError('STRAP577_OPEN_SECTION')
    return poly


def cut(points, width=.062):
    # First axis lies in the shoulder-to-hip plane; the third crosses it.
    slope=.38;scale=math.sqrt(1+slope*slope)
    up=np.array([-slope,0,1])/scale
    across=np.array([1,0,slope])/scale
    center=np.array([.014,0,1.31])
    p=points-center;u=p@up;y=p[:,1];w=p@across
    theta=np.linspace(-1.02,math.pi+1.02,95)
    direction=np.column_stack((np.sin(theta),-np.cos(theta)))
    cols=[]
    for offset in np.linspace(-width/2,width/2,5):
        mask=np.abs(w-offset)<.009
        poly=hull(np.column_stack((u[mask],y[mask])))
        start=(poly.min(axis=0)+poly.max(axis=0))*.5
        edge=np.roll(poly,-1,axis=0)-poly
        outward=np.column_stack((edge[:,1],-edge[:,0]))
        dot=direction@outward.T
        distances=np.divide(np.sum((poly-start)*outward,axis=1),dot,
                            out=np.full_like(dot,np.inf),where=dot>1.e-9)
        travel=distances.min(axis=1)
        if (travel<=0).any() or not np.isfinite(travel).all():raise ValueError('STRAP577_INVALID_SECTION')
        hits=start+(travel[:,None]+.005)*direction
        col=center+np.outer(hits[:,0],up)+offset*across
        col[:,1]+=hits[:,1];cols.append(col)
    band=np.array(cols).transpose(1,0,2)
    # Separate sections can have slightly different axes under a raised arm.
    # Preserve cut width along the curved surface around the shoulder.
    centerline=band[:,2].copy()
    for step in range(3):
        centerline[1:-1]=(centerline[:-2]+2*centerline[1:-1]+centerline[2:])/4
    delta=band[:,-1]-band[:,0]
    normalized=delta/np.maximum(.001,np.linalg.norm(delta,axis=1))[:,None]
    fitted=centerline[:,None,:]+normalized[:,None,:]*np.linspace(-width/2,width/2,5)[None,:,None]
    normal=direction[:,0,None]*up+np.outer(direction[:,1],[0,1,0])
    gaps=np.sum((band-fitted)*normal[:,None,:],axis=2).max(axis=1)
    # Lift the whole strip over any proud shoulder, maintaining the original cut.
    padded=np.pad(np.maximum(gaps,0),(2,2),mode='edge')
    clearance=np.maximum.reduce([padded[k:k+len(gaps)] for k in range(5)])
    return fitted+normal[:,None,:]*(.002+clearance[:,None,None])
