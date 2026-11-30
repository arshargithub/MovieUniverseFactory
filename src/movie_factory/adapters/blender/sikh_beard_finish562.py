"""Give the broad groups relief beneath a finer, locally varied boundary fringe."""
import json
import numpy as np

def ease(t):
    t=np.clip(t,0,1);return t*t*(3-2*t)

def fit(bpy,root,h,geometry,soft_relief=False):
    src=root/'results/sikh562-groom/wave-field.npz'
    h.checked(src,'0a3a3ba1875fb917a4760fd6f01fff0b80f578a1ce838e513f1368ac89c147cf')
    arr=np.load(src,allow_pickle=False)['relief'];dy,dx=np.gradient(arr)
    pose=root/'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-front/frames.json'
    h.checked(pose,'f0d176f1a8c3409e3deedbe7960d74160ff860ff711fbdf5a02538ce7f280ec5')
    cam=np.asarray(json.loads(pose.read_text())['frames'][0]['camera_matrix'])
    basis,eye=cam[:3,:3],cam[:3,3];scale=768/(3.82*1.15)
    def sample(grid,x,y):
        a=np.clip(x/2,0,382.99);b=np.clip(y/2,0,382.99);i=a.astype(int);j=b.astype(int);f=a-i;g=b-j
        return (1-f)*((1-g)*grid[j,i]+g*grid[j+1,i])+f*((1-g)*grid[j,i+1]+g*grid[j+1,i+1])
    def project(pts,mat):
        return (pts[:,:3]@mat[:3,:3].T+mat[:3,3]-eye)@basis*scale
    rng=np.random.default_rng(562192)
    edge=bpy.data.objects['Beard | irregular free curling boundary']
    last=np.full(3,100.);retained=0;total=0
    for sp in edge.data.splines:
        n=len(sp.points);pts=np.empty((n,4),'f');sp.points.foreach_get('co',pts.ravel())
        first=pts[0,:3].copy()
        if np.linalg.norm(first-last)>.023:
            group=rng.random();spread=rng.uniform(.34,.75)
            if group>.90:spread=rng.uniform(.72,.87)
        last=first
        keep=group>.39 and rng.random()<.62
        length=spread*rng.uniform(.83,1.04)
        if soft_relief:length*=.85
        pts[:,:3]=first+(pts[:,:3]-first)*length
        sp.points.foreach_set('co',pts.ravel())
        rad=np.empty(n,'f');sp.points.foreach_get('radius',rad)
        rad*=rng.uniform(.37,.72) if keep else 0.
        sp.points.foreach_set('radius',rad);retained+=int(keep);total+=1
    profile_record=root/'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-profile/frames.json'
    h.checked(profile_record,'85aad5ee6afbcd174e4f59adefdbf1cfa670740ee7d050750db3e3fc5c210cc6')
    side_cam=np.asarray(json.loads(profile_record.read_text())['frames'][0]['camera_matrix'])
    side_axis,side_eye=side_cam[:3,:3],side_cam[:3,3]
    for ob in bpy.context.scene.objects:
        if ob.hide_render or not ob.name.startswith('Beard |') or ob.type not in ('MESH','CURVE'):continue
        pts,counts=geometry.surface(ob);m=np.asarray(ob.matrix_world);q=project(pts,m)
        if soft_relief:
            # Measured positive-profile leading edge and the C191 parent agree
            # near the lip but differ by 8-15 px below the anatomical chin.
            world=pts[:,:3]@m[:3,:3].T+m[:3,3]
            side=(world-side_eye)@side_axis*scale
            sx,sy=239+side[:,0],325-side[:,1]
            correction=np.interp(sy,[423,442,457,471,481,500,519,536,549,567,587,600,627],[0,0,0,7,12,14,4,9,12,13,12,12,0])
            correction*=ease((115-sx)/75)
            xx,yy=384+q[:,0],384-q[:,1]
            edge_lift=np.interp(xx,[200,230,258,280,308,340,377,401,430,460,491,520,559],[0,3,12,10,6,4,1,3,5,10,14,4,0])
            edge_lift+=3.7*np.sin(xx*.093+.035*side[:,2])+2.2*np.sin(xx*.17-.023*side[:,2])
            edge_lift*=ease((yy-575)/107)
            delta=(correction[:,None]*side_axis[:,0]+edge_lift[:,None]*basis[:,1])/scale
            pts[:,:3]+=delta@np.linalg.inv(m[:3,:3]).T
            geometry.assign(ob,pts,counts)
        x=384+q[:,0];y=384-q[:,1]
        ix=np.flatnonzero((x>228)&(x<523)&(y>497)&(y<688))
        if not len(ix):continue
        x=x[ix];y=y[ix];w=ease((x-228)/43)*ease((522-x)/43)*ease((y-498)/43)*ease((691-y)/34)
        lift=np.clip(sample(arr,x,y)*7.4,-6.7,5.5)
        along=12*sample(dx,x,y);down=8*sample(dy,x,y)
        if soft_relief:w*=.31
        delta=w[:,None]*(along[:,None]*basis[:,0]-down[:,None]*basis[:,1]+lift[:,None]*basis[:,2])/scale
        pts[ix,:3]+=delta@np.linalg.inv(m[:3,:3]).T
        geometry.assign(ob,pts,counts)
        if ob.name=='Beard | lower jaw fine and coarse locks':
            offsets=np.r_[0,np.cumsum(counts)]
            for sp,a,b in zip(ob.data.splines,offsets[:-1],offsets[1:]):
                sel=q[a:b:4];signal=np.median(sample(arr,384+sel[:,0],384-sel[:,1]))
                sp.material_index=int(np.clip(sp.material_index+(1 if signal>.35 else -1 if signal<-.36 else 0),0,len(ob.data.materials)-1))
    return dict(reference_volume=True,neighbors562=True,mouth_window562=True,lower_groom562=True,fringe562=True,
                retained_fringe_fibres=retained,initial_fringe_fibres=total)
