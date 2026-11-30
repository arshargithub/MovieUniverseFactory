"""Give hanging groups depth around the jaw while retaining the cleared cheek and lip."""
import json
import numpy as np

def ease(v):
    v=np.clip(v,0,1);return v*v*(3-2*v)

def correct(bpy,head,root,geo):
    H=np.array(head.matrix_world);inv=np.linalg.inv(H);scale=768/(3.82*1.15)
    F,S=[np.array(json.loads((root/f'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-{v}/frames.json').read_text())['frames'][0]['camera_matrix']) for v in ('front','profile')]
    mat=np.array([F[:3,0],S[:3,0],F[:3,1]])
    def project(v):
        w=v@H[:3,:3].T+H[:3,3]
        f=(w-F[:3,3])@F[:3,:3]*scale
        mirrored=v.copy();mirrored[:,0]=abs(mirrored[:,0])
        sw=mirrored@H[:3,:3].T+H[:3,3];s=(sw-S[:3,3])@S[:3,:3]*scale
        return 384+f[:,0],384-f[:,1],239+s[:,0],325-s[:,1]
    # A terminal strand must turn around the volume in depth as it arrives
    # at the outer silhouette. A front-camera shell produces a diagonal seam
    # in profile if all tips stop on its leading face.
    obj=bpy.data.objects['Beard | hanging terminal curls']
    pts,counts=geo.surface(obj);T=np.asarray(obj.matrix_world);world=pts[:,:3]@T[:3,:3].T+T[:3,3]
    f=(world-F[:3,3])@F[:3,:3]*scale;s=(world-S[:3,3])@S[:3,:3]*scale
    x,y=384+f[:,0],384-f[:,1];old_side=239+s[:,0]
    rows=[490,515,540,560,580,600,615,630,645,660,675,682,690,698]
    left=[231,231,237,243,249,259,269,280,292,306,326,344,368,382]
    right=[507,507,508,508,500,497,492,484,473,459,444,428,402,383]
    fore=[56,44,40,40,41,44,46,50,55,62,72,81,95,103]
    aft=[239,236,231,223,210,188,178,159,151,130,118,112,103,105]
    L,R,P,Q=[np.interp(y,rows,v) for v in (left,right,fore,aft)]
    sgn=np.clip((2*x-R-L)/np.maximum(3,R-L),-1,1)
    half=np.maximum(3,(Q-P)/2);centre=(Q+P)/2
    rng=np.random.default_rng(203562);choice=rng.uniform(0,1,len(counts))
    # Some tips come from the sides and underside, not all from the front.
    side=np.repeat(np.where(choice<.23,-rng.uniform(.1,.82,len(counts)),rng.uniform(.22,.95,len(counts))),counts)
    jitter=np.repeat(rng.uniform(-2,2,len(counts)),counts)
    dest=centre-half*np.sqrt(1-sgn*sgn)*side+jitter
    newside=.97*dest+.03*old_side
    lift=ease((y-653)/31)*ease((99-abs(x-382))/54)
    delta=np.stack([np.zeros_like(x),newside-old_side,-7.3*lift],axis=1)@np.linalg.inv(mat).T/scale
    pts[:,:3]+=delta@np.linalg.inv(T[:3,:3]).T
    geo.assign(obj,pts,counts)
    # At source resolution a stray glint must stay fine against the neck.
    obj.data.bevel_depth*=.81
    # Individual clump boundaries continue through depth. The supporting coat
    # finishes inside the free tips, leaving an actual gap between groups.
    controls=[(np.array([222,240,260,278,302,325,352,378,401,430,456,477,496,515,531]),np.array([502,565,606,636,657,672,682,688,686,680,664,648,622,552,500])),
              (np.array([19,30,38,49,64,80,97,111,127,144,162,180,196,215,238,257]),np.array([485,530,568,595,607,613,610,603,599,590,575,555,531,501,452,401]))]
    moved=0
    for ob in bpy.context.scene.objects:
        if ob.hide_render or not ob.name.startswith('Beard |') or ob.type not in ('CURVE','MESH'):continue
        pts,cnt=geo.surface(ob);T=np.linalg.solve(H,np.asarray(ob.matrix_world));v=pts[:,:3]@T[:3,:3].T+T[:3,3]
        x,y,sx,sy=project(v);d=np.minimum(np.interp(x,*controls[0])-y,np.interp(sx,*controls[1])-sy)
        w=ease((53-d)/44)*ease((y-548)/76)
        theta=np.arctan2(v[:,0],-(v[:,1]+.51))
        phi=theta+.056*np.sin(3*theta+.034*y)+.042*np.sin(7*theta-.041*y)
        split=(1-np.cos(17*phi+.47*np.sin(5*phi)+.44*np.sin(2*theta)))*.5
        gap=split**2.4
        is_tip=ob.name=='Beard | hanging terminal curls'
        is_mesh=cnt is None
        inset=w*((.012 if is_tip else .033 if is_mesh else .017)+(.049 if is_tip else .087)*gap)
        if ob.name=='Beard | outer draped groups':
            attr=ob.data.attributes['Coat coverage'];values=np.empty(len(v),'f');attr.data.foreach_get('value',values)
            values*=1-w*(.28+.69*gap);attr.data.foreach_set('value',values)
        # Interior hair recedes in the valleys. A few centres reach farther down.
        up=w*((1.2 if is_tip else 5.5 if is_mesh else 3.)+(12 if is_tip else 18)*gap-(2.4 if is_tip else 0)*(1-split))
        v[:,0]-=np.sin(theta)*inset;v[:,1]+=np.cos(theta)*inset;v[:,2]+=up/scale
        pts[:,:3]=(v-T[:3,3])@np.linalg.inv(T[:3,:3]).T;geo.assign(ob,pts,cnt)
        moved+=int(np.count_nonzero(w>.1))
    return dict(volumetric_terminal_hairs562=len(counts),terminal_group_vertices=moved)
