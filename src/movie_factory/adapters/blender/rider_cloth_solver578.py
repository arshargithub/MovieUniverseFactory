"""Inextensible warp/weft solve with a measured seated-clothing obstacle."""
import numpy as np


def sample_front(front,x,z):
    # Sample a compact collar/chest chart in head local coordinates.
    grid=np.empty((len(z),len(x)))
    for j,zz in enumerate(z):
        for i,xx in enumerate(x):
            depth=front(xx,zz)
            grid[j,i]=np.nan if depth is None else depth
    return grid


def solve(seed,front):
    rows,cols,_=seed.shape
    t=np.linspace(0,1,rows)
    def ease(q):
        q=q.clip(0,1);return q*q*(3-2*q)
    axis=seed.mean(1)
    axis[:,0]+=.04*ease((t-.11)/.35)
    axis[:,1]-=.14*ease((t-.08)/.3)
    cut=np.linalg.norm(np.diff(seed,axis=1),axis=2)
    # Open the gathered selvage into long bias folds. Consecutive material
    # segments form a ply rather than alternating like a concertina.
    degree=[8,15,20,40,-49,-27,50,22,-55,30]
    angle=np.deg2rad(np.array(degree)[None,:]+11*np.sin(5*t[:,None]+np.linspace(-1,2,10)[None,:]))
    # Keep the bundle compact as it crosses the shoulder, then allow
    # its bundled plies to open down the chest under their own weight.
    opening=ease((t-.39)/.43)
    narrow=np.deg2rad(np.array([-132,-66,70,56,-60,-55,68,55,-53,50]))[None,:]
    angle=opening[:,None]*angle+(1-opening[:,None])*narrow
    dx=np.cos(angle);dy=np.sin(angle)
    v=np.linspace(-1.,1.,cols)
    steps=cut[:,:,None]*np.stack((dx,dy,np.zeros_like(dx)),axis=2)
    cross=np.concatenate((np.zeros((rows,1,3)),np.cumsum(steps,axis=1)),axis=1)
    cross-=cross.mean(1)[:,None]
    guide=seed.copy()
    turn=ease((t-.10)/.35)
    guide+=(axis-seed.mean(1))[:,None]+turn[:,None,None]*(cross-(seed-seed.mean(1)[:,None]))
    # Carry the returning selvage outboard over the shoulder before it
    # turns down onto the chest. It consumes material in the turn and
    # leaves that edge naturally higher than the innermost hanging ply.
    sel=(1.-v[None,:])/2.
    up=np.sin(np.pi*np.clip((t-.14)/.55,0,1))**2
    guide[:,:,0]-=.15*up[:,None]*sel
    guide[:,:,2]+=.22*up[:,None]*sel
    guide[:,:,2]+=(ease((t-.43)/.52)[:,None]*(.38*(1-v[None,:])**2/4+.06*np.cos(3*v)))
    xs=np.linspace(-2.65,-.07,86);zs=np.linspace(-4.6,-.78,118)
    support=sample_front(front,xs,zs)
    def limit(points):
        x=points[:,:,0];z=points[:,:,2]
        px=(x-xs[0])/(xs[1]-xs[0]);pz=(z-zs[0])/(zs[1]-zs[0])
        i=np.floor(px).astype(int).clip(0,len(xs)-2);j=np.floor(pz).astype(int).clip(0,len(zs)-2)
        u=(px-i).clip(0,1);v=(pz-j).clip(0,1)
        depths=[support[j,i],support[j,i+1],support[j+1,i],support[j+1,i+1]]
        weights=[(1-u)*(1-v),u*(1-v),(1-u)*v,u*v]
        den=sum(w*np.isfinite(d) for w,d in zip(weights,depths))
        y=sum(w*np.nan_to_num(d) for w,d in zip(weights,depths))/np.maximum(den,.001)
        active=(den>.65)&(px>=0)&(px<len(xs)-1)&(pz>=0)&(pz<len(zs)-1)&(t[:,None]>.16)
        # A few millimeters of thickness at the underside of the drape.
        return np.where(active,y-.041,10.)
    clear=limit(guide)
    # Use the backmost ply as the contact course. Positive *and*
    # negative offsets matter here: clearance alone leaves an empty
    # bridge between the ear and chest. Ignore rays outside the coat.
    gap=np.where(clear<9,clear-guide[:,:,1],np.inf)
    offset=np.min(gap,axis=1)
    valid=np.where(np.isfinite(offset))[0]
    if len(valid):
        offset=np.interp(np.arange(rows),valid,offset[valid])
        offset=np.convolve(np.pad(offset,(2,2),mode="edge"),[.1,.2,.4,.2,.1],mode="valid")
        guide[:,:,1]+=offset[:,None]*ease((t-.08)/.17)[:,None]*(ease((t-.23)/.22))[:,None]
    # Diagonal folds let a long outer corner return over a shorter ply.
    # Redistribute the fixed material length along every individual warp.
    # Let the hem move instead of stretching yarn over the shoulder.
    points=guide.copy()
    warp=4.17/(rows-1)
    for k in range(cols):
        column=guide[:,k]
        arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(column,axis=0),axis=1))]
        distances=np.minimum(t*4.17,arc[-1])
        points[:,k]=np.column_stack([np.interp(distances,arc,column[:,j]) for j in range(3)])
    sewn=ease((t-.15)/.23)
    points=seed+(points-seed)*sewn[:,None,None]
    preferred=points.copy()
    def edges(a,b,wa,wb,target,rate):
        delta=b-a
        dl=np.linalg.norm(delta,axis=2)
        fix=delta*(rate*(dl-target)/np.maximum(1e-8,dl))[:,:,None]
        a+=fix*wa
        b-=fix*wb
    for it in range(850):
        # The first course is stitched to the turban and has infinite
        # mass in this solve. Paired disjoint edges avoid order bias.
        for k in (0,1):
            a=points[k:-1:2];b=points[k+1::2]
            wa=np.full((len(a),1,1),.5);wb=wa.copy()
            if k==0:wa[0]=0.;wb[0]=1.
            edges(a,b,wa,wb,warp,.95)
        for k in (0,1):
            a=points[1:,k:-1:2];b=points[1:,k+1::2]
            edges(a,b,.5,.5,cut[1:,k::2],.96)
        points[1:]+=.0009*(preferred[1:]-points[1:])
        if it%5==0:
            ceiling=limit(points)
            delta=np.where(ceiling<9,ceiling-points[:,:,1],np.inf).min(1)
            delta=np.where(np.isfinite(delta),delta,0).clip(-.05,.05)
            press=ease((t-.25)/.16)*(1.-.84*ease((t-.37)/.23))
            points[:,:,1]+= .17*(delta*press)[:,None]
        if it%3==0:
            ceiling=limit(points)
            points[1:,:,1]=np.minimum(points[1:,:,1],ceiling[1:])
        points[t<=.14]=seed[t<=.14]
    # A diagonal return pleat reveals the shorter outer hem over the
    # longer inner leaf. Rotate the cut material about its own crease.
    stable=points.copy()
    hinge_col=-.6+2.9*ease((t-.22)/.78)
    lo=np.floor(np.clip(hinge_col,0,cols-1.01)).astype(int)
    mix=(hinge_col-lo).clip(0,1)
    hinge=points[np.arange(rows),lo]*(1-mix[:,None])+points[np.arange(rows),lo+1]*mix[:,None]
    tangent=np.gradient(hinge,axis=0)
    kernel=np.hanning(19);kernel/=kernel.sum()
    tangent=np.column_stack([np.convolve(np.pad(axis,9,mode="edge"),kernel,mode="valid") for axis in tangent.T])
    tangent/=np.maximum(1.e-8,np.linalg.norm(tangent,axis=1)[:,None])
    delta=points-hinge[:,None]
    k=tangent[:,None]
    angle=-1.96*ease((t-.25)/.44)
    c=np.cos(angle)[:,None,None];s=np.sin(angle)[:,None,None]
    turned=hinge[:,None]+delta*c+np.cross(k,delta)*s+k*(delta*k).sum(2)[:,:,None]*(1-c)
    points=np.where(np.arange(cols)[None,:,None]<hinge_col[:,None,None],turned,points)
    for it in range(1400):
        for k in (0,1):
            a=points[k:-1:2];b=points[k+1::2]
            wa=np.full((len(a),1,1),.5);wb=wa.copy()
            if k==0:wa[0]=0.;wb[0]=1.
            edges(a,b,wa,wb,warp,.95)
            edges(points[1:,k:-1:2],points[1:,k+1::2],.5,.5,cut[1:,k::2],.96)
        if it%2==0:
            for j in range(4):
                a=points[24+j:-2:4];b=points[26+j::4]
                dl=np.linalg.norm(b-a,axis=2)
                edges(a,b,.5,.5,np.maximum(dl,1.89*warp),.68)
        points[t<=.30]=stable[t<=.30]
        if it%4==0:points[t>.30,:,1]=np.minimum(points[t>.30,:,1],limit(points)[t>.30])
    return points
