"""Form a bias-set lower leaf on the physical sheet, using the photographed outline."""
import numpy as np

def smooth(t):
    t=np.clip(t,0.,1.)
    return t*t*(3.-2.*t)

def released_target(base,sim,support):
    rows,cols=sim.shape[:2]
    t,u=np.meshgrid(np.linspace(0,1,rows),np.linspace(0,1,cols),indexing='ij')
    reference_u=[0,.10,.20,.28,.39,.52,.61,.74,.86,1.]
    # Turn the outer material back under itself; a shorter outside ply
    # physically overlaps the long central one at the foot of the panel.
    lower_x=np.interp(u,reference_u,[-1.45,-1.60,-1.76,-1.67,-1.47,-1.22,-1.08,-.91,-.68,-.43])
    lower_lift=np.interp(u,reference_u,[.43,.30,.22,.14,.02,-.04,-.01,.025,-.035,-.12])
    plane=np.interp(u,reference_u,[.24,.17,.095,.040,.095,.17,.065,.15,.05,.075])
    center=sim.mean(1,keepdims=True)
    desired=np.array(sim,copy=True)
    weight=smooth((t-.20)/.37)
    desired[:,:,0]=sim[:,:,0]*(1-weight)+weight*(lower_x+.18*(1-t))
    under=np.median(sim[:,:,2],axis=1,keepdims=True)
    desired[:,:,2]=sim[:,:,2]*(1-weight)+weight*(under+lower_lift*smooth((t-.24)/.65))
    # The falling lengths follow gravity above the chest, with a shallow
    # turn around the band. Each visible fold approaches a distinct plane.
    bedding=support.ceiling(desired)
    support_y=np.minimum(np.percentile(sim[:,:,1],42,axis=1,keepdims=True)+.13,bedding)
    # Where material doubles back, keep the short leaf in front.
    desired[:,:,1]=sim[:,:,1]*(1-weight)+weight*(support_y-plane)
    return desired

def softened_cover(coarse):
    """Round coarse reversals in the facial pleats and keep the actual root and tuck."""
    from movie_factory.adapters.blender.rider_fabric578 import subdivide
    panel=subdivide(coarse,3)
    # Inset each sharp zigzag by replacing only its corner with a
    # quadratic arc. Keeping the curve inside the original facets avoids
    # cubic overshoot nearer the face or through an adjacent pleat.
    rounded=panel.copy()
    for c in range(1,10):
        left,tip,right=coarse[:,c-1],coarse[:,c],coarse[:,c+1]
        rounded[:,3*c]=.09*left+.82*tip+.09*right
    fade=smooth((np.arange(len(panel))-16)/9)*smooth((76-np.arange(len(panel)))/8)
    return panel+(rounded-panel)*fade[:,None,None]


def separate_plies(panel):
    """Set an explicit over/under order at each true triangle intersection."""
    from scipy.ndimage import gaussian_filter
    from fabric_proof import actual_crossings
    from movie_factory.adapters.blender.rider_fabric578 import layout
    result=panel.copy()
    n,m=result.shape[:2]
    for step in range(40):
        aa,bb=actual_crossings(result)
        if not len(aa):return result
        verts,faces=layout(result)
        tri=np.array([(f[0],f[i],f[i+1]) for f in faces for i in range(1,len(f)-1)])
        active=np.zeros((n,m))
        def coords(ids):
            v=ids-187
            return np.column_stack((17+v//m,v%m))
        for a,b in zip(aa,bb):
            ca,cb=coords(tri[a]),coords(tri[b])
            if min(ca[:,0].min(),cb[:,0].min())<17:raise ValueError('A collision has reached the frozen root')
            front,back=(ca,cb) if ca[:,1].mean()<cb[:,1].mean() else (cb,ca)
            f=result[front[:,0],front[:,1]];q=result[back[:,0],back[:,1]]
            # Compare the depth of the two intersecting sheets. Move a
            # neighbourhood on the lower-index ply, with a diminishing falloff.
            delta=np.clip(f[:,1].max()-q[:,1].min()+.030,.03,.17)
            for r,c in front:active[r,c]=max(active[r,c],delta)
        # Smoothly carry the correction into neighbouring yarns. Keeping
        # the same fold index on both plies fixed would introduce new spikes.
        from scipy.ndimage import maximum_filter
        spread=gaussian_filter(maximum_filter(active,size=(5,3)),(2.2,1.0))
        result[:,:,1]-=np.maximum(active*.76,spread)
    return result
