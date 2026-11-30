"""Retain the integrated native cheek attachment and fit the outer edge at portrait scale."""
import json
import numpy as np

def ease(x):
    t=np.clip(x,0,1);return t*t*(3-2*t)

def fit(bpy,head,root,h,geo):
    p=root/'.runtime/factory-native/sikh552-rider-face-turban-c198-lowerenvelope562-dress/scene.blend'
    sr=json.loads((root/'results/sikh552-head/lowerenvelope562-c198-dress-run.json').read_text())['artifacts']['native']
    h.checked(p,sr['sha256'])
    scene=bpy.context.scene;co=bpy.data.objects['Beard | outer draped groups']
    objs={ob.name:ob for ob in scene.objects if not ob.hide_render and ob.name.startswith('Beard |') and ob!=co and ob.type in ('CURVE','MESH')}
    original=list(objs)
    with bpy.data.libraries.load(str(p),link=False) as (src,dest):
        if not set(original)<=set(src.objects):raise ValueError('Missing same-owner shape control')
        dest.objects=list(original)
    H=np.asarray(head.matrix_world);scale=768/(3.82*1.15)
    poses=[np.array(json.loads((root/f'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-{v}/frames.json').read_text())['frames'][0]['camera_matrix']) for v in ('front','profile')]
    def project(w):
        f,s=[(w-a[:3,3])@a[:3,:3]*scale for a in poses]
        return 384+f[:,0],239+s[:,0],384-f[:,1],325-s[:,1]
    def back_weight(x,s,y,sy):
        # Use the original approved cheek attachment behind the jaw. This
        # specifically includes the connection from the sideburn into the
        # posterior beard at ear height.
        back=np.interp(sy,[280,335,370,405,433,455,487,521,562,598,630],[173,170,165,150,154,167,178,180,158,128,106])
        posterior=ease((s-back+12)/46)*ease((sy-292)/35)*ease((638-sy)/34)
        attachment=(1-ease((y-463)/46))*ease((abs(x-382)-35)/22)
        return np.maximum(posterior,attachment)
    n=0
    for name,old in zip(original,dest.objects):
        ob=objs[name];pts,counts=geo.surface(ob);base,_=geo.surface(old)
        if pts.shape!=base.shape:raise ValueError('The frozen owner topology changed')
        T=np.asarray(ob.matrix_world)
        w=base[:,:3]@T[:3,:3].T+T[:3,3];x,s,y,sy=project(w)
        wt=back_weight(x,s,y,sy)
        # Protect the temple / skin from being exposed through the upper rear.
        pts[:,:3]+=wt[:,None]*(base[:,:3]-pts[:,:3]);geo.assign(ob,pts,counts)
        n+=int(np.count_nonzero(wt>.5))
    for x in dest.objects:bpy.data.objects.remove(x,do_unlink=True)
    pts,cnt=geo.surface(co);T=np.asarray(co.matrix_world);w=pts[:,:3]@T[:3,:3].T+T[:3,3];x,s,y,sy=project(w)
    attr=co.data.attributes['Coat coverage'];alpha=np.empty(len(pts),'f');attr.data.foreach_get('value',alpha)
    alpha*=1-back_weight(x,s,y,sy)
    # Also fade the supporting surface before the free outline, keeping
    # variable amounts under independently terminating actual hairs.
    hem=np.interp(x,[222,240,260,278,302,325,352,378,401,430,456,477,496,515,531],[502,565,606,636,657,672,682,688,686,680,664,648,622,552,500])
    alpha*=.16+.84*ease((hem-y+4)/25)
    attr.data.foreach_set('value',alpha)
    rows=[480,495,510,525,540,555,570,585,600,615,630,645,660,675,682,687]
    left=[231,231,232,234,237,242,247,250,259,269,280,292,306,326,344,369];right=[507,507,506,506,508,509,503,499,497,492,484,473,459,444,428,396]
    controls=root/'results/sikh562-groom/edges-200.npz';h.checked(controls,'bbe1def4a52845d991d81e5db64b102737aa63ff56f3e19e3402aee24a271def')
    d=np.load(controls,allow_pickle=False);rr=d['rows']
    for ob in [*objs.values(),co]:
        pts,cnt=geo.surface(ob);T=np.asarray(ob.matrix_world);world=pts[:,:3]@T[:3,:3].T+T[:3,3]
        x,s,y,sy=project(world);l=np.interp(y,rr,d['edges'][:,0]);r=np.interp(y,rr,d['edges'][:,1]);centre=(l+r)/2
        amt=np.where(x<centre,np.interp(y,rows,left)-l,np.interp(y,rows,right)-r)
        influence=ease((abs(x-centre)/np.maximum(13,(r-l)/2)-.40)/.59)*ease((y-484)/30)*ease((691-y)/7)
        shift=np.clip(amt,-17,17)*influence
        pts[:,:3]+=shift[:,None]*np.linalg.solve(T[:3,:3],poses[0][:3,0])/scale;geo.assign(ob,pts,cnt)
    return dict(preserved_native_posterior562=n,fit_terminal_widths=True)
