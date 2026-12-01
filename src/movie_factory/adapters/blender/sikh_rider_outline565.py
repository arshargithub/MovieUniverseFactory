"""Fit the crown to the registered hero contour and carry the same cotton through its root."""
from pathlib import Path
import numpy as np

def ease(x):
    t=np.clip(x,0,1)
    return t*t*(3-2*t)

def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'5340ee0bdf1356db4ed66ce992e9e8e92df7be0f3bf70a42534f7319ef96395d')
    profile=root/'results/sikh565-crown/edges.npz'
    h.checked(profile,'0d5b0d25f6f688b3ab13ab8d29de8c11ebda22b8dab129491842d53c9142ff28')
    curves=np.load(profile,allow_pickle=False)
    assert all(curves[k].shape==(768,) and np.isfinite(curves[k]).all() for k in curves)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    obj=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    head=bpy.data.objects['Sikh rider head'];mesh=obj.data
    graph=bpy.context.evaluated_depsgraph_get()
    assert np.allclose(obj.matrix_world,head.matrix_world,atol=1e-5)
    skin=BVHTree.FromObject(head,graph)
    blocks=list(mesh.shape_keys.key_blocks)
    def positions(points):
        p=np.empty((len(points),3),dtype='f');points.foreach_get('co',p.ravel());return p
    # Collect copies before making updates to Blender's basis/mesh storage.
    poses=[positions(key.data) for key in blocks]
    coords=poses[0].copy();size=175*321
    crown=coords[:size].astype(float)
    x,y,z=crown.T
    s=768/(3.82*1.15);co=np.cos(np.deg2rad(32));si=np.sin(np.deg2rad(32))
    centered=np.column_stack([x+.000445,y+.1712,z-.06])
    def correction(side):
        basis=np.array([side*co,-si,0]);up=np.array([side*.00883,.01413,.999861])
        px=384+s*(centered@basis);py=384-s*(centered@up)
        axis=np.arange(768)
        top=np.interp(px,axis,curves['top_native']);paint=np.interp(px,axis,curves['top_source'])
        vt=ease((px-165)/28)*ease((543-px)/30)*(1-ease((py-top)/71))
        dz=vt*np.clip(top-paint,-17,19)/s
        rear=np.interp(py,axis,curves['rear_native']);target=np.interp(py,axis,curves['rear_source'])
        wr=ease((py-260)/36)*ease((490-py)/14)*(1-ease(abs(px-rear)/65))
        dx=np.clip(target-rear,-15,22)*wr/s
        # The two strongest original diagonal laps turn over a distinct fabric edge.
        relief=np.zeros_like(px)
        for ys,xs in [([95,124,160,195,231,273,310,353,395,430],[451,410,364,321,281,241,208,182,162,160]),
                      ([109,134,163,194,228,267,305,345,388,431],[494,473,443,407,366,321,281,246,215,202])]:
            dist=px-np.interp(py,ys,xs)
            relief+=(.025*np.exp(-((dist+4)/6.5)**2)-.024*np.exp(-((dist-3)/4.5)**2))*ease((py-ys[0]+6)/14)*ease((ys[-1]-py)/25)
        normal=side*x*.55-(y+.1)*.8
        relief*=ease((normal+.05)/.65)*ease((py-top+2)/13)
        return dx[:,None]*basis+dz[:,None]*np.array([0,0,1])+relief[:,None]*np.array([-side*si,-co,.24])
    left=correction(1);right=correction(-1)
    mix=ease((x+.24)/.48)[:,None]
    delta=(1-mix)*left+mix*right
    angle=np.tile(np.linspace(-np.pi,np.pi,321),175)
    # Narrow the frontal lateral shoulders above the ears. The source camera governs
    # the long rearward rake. Leave the fitted forehead edge and its skin contact intact.
    front_weight=ease((z-.53)/.27)*(1-ease((z-1.45)/.24))
    delta[:,0]-=.088*np.sin(angle)*front_weight*np.abs(np.sin(angle))**3
    delta[:,2]+=.020*front_weight*np.cos(angle)
    row=np.repeat(np.arange(175),321);col=np.tile(np.arange(321),175)
    pin=(1-ease(abs(col-87)/12))*(1-ease(row/11))
    brow=(1-ease(abs(angle)/1.0))*(1-ease(row/17))
    delta*=1-np.maximum(pin,brow)[:,None]
    delta[(row==0)&((abs(col-87)<=5)|(abs(col-160)<=23))]=0
    candidate=crown+delta
    cleared=[]
    for i in range(len(crown)):
        if row[i]==0 or not -.45<candidate[i,2]<1.82:continue
        xx,yy,zz=candidate[i];ray=Vector((float(xx),float(yy),0))
        if ray.length<.22:continue
        ray.normalize();hit=skin.ray_cast(Vector((0,0,float(zz)))+3*ray,-ray,4)[0]
        if hit is None:continue
        shift=hit.dot(ray)+.019-xx*ray.x-yy*ray.y
        if shift>0:
            delta[i]+=np.asarray(ray)*shift;cleared.append(shift)
    # Fold the existing strip toward the reader at its secured root. Integrate its
    # actual crosswise segment lengths in the new directions; the far end is pinned.
    rows=coords[size:].reshape(77,11,3).copy()
    widths=np.linalg.norm(np.diff(rows,axis=1),axis=2)
    newrows=rows.copy()
    for j,line in enumerate(rows):
        t=(j+1)/77
        w=ease(t/.13)*(1-ease((t-.44)/.32))
        if w==0:continue
        mean_direction=line[-1]-line[0]
        across=np.array([co,-si,.04]);across/=np.linalg.norm(across)
        if np.dot(mean_direction,across)<0:across=-across
        normal=np.array([-si,-co,0])
        aim=[]
        for k in range(10):
            old=(line[k+1]-line[k])/widths[j,k]
            phi=.64*np.sin(2*np.pi*(k/10+.29*t))
            direction=(1-w)*old+w*(np.cos(phi)*across+np.sin(phi)*normal)
            aim.append(direction/np.linalg.norm(direction)*widths[j,k])
        curve=np.vstack([np.zeros(3),np.cumsum(aim,axis=0)])
        newrows[j]=curve-curve.mean(axis=0)+line.mean(axis=0)+w*np.array([-.055,-.025,.002])
    assert np.max(np.abs(np.linalg.norm(np.diff(newrows,axis=1),axis=2)-widths))<2e-6
    assert np.max(abs(newrows[-1]-rows[-1]))==0
    for key,p in zip(blocks,poses):
        p[:size]+=delta
        if key==blocks[0]:p[size:]=newrows.reshape(-1,3)
        key.data.foreach_set('co',p.ravel())
    mesh.vertices.foreach_set('co',poses[0].ravel())
    inner=bpy.data.objects['Pagg | turned temple selvage']
    edge=positions(inner.data.vertices);edge.reshape(9,320,3)[:]+=delta[:320]
    inner.data.vertices.foreach_set('co',edge.ravel());inner.data.update()
    uv=mesh.uv_layers.active
    for i,poly in enumerate(list(mesh.polygons)[174*320:]):
        j,k=divmod(i,10);poly.material_index=0
        for loop,(colnum,rnum) in zip(poly.loop_indices,((k,j),(k,j+1),(k+1,j+1),(k+1,j))):
            t=rnum/77;u=colnum/10
            uv.data[loop].uv=((82+colnum)/320+.065*t*(u-.5)+.033*t,.005+.60*t+.12*t*(u-.5))
    mesh.update();bpy.context.view_layer.update()
    h.report(out,'patch-evidence.json',dict(parent=parent.parent.name,forehead_seam_displacement=float(abs(delta[140:180]).max()),
        free_end_displacement=float(abs(newrows[-1]-rows[-1]).max()),root_seam=float(abs(delta[82:93]).max()),
        maximum_width_error=float(np.max(abs(np.linalg.norm(np.diff(newrows,axis=1),axis=2)-widths))),
        shared_material=mesh.materials[0].name,clearance_adjustments=len(cleared)))
    h.report(out,'snapshot.json',h.snapshot(bpy));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
