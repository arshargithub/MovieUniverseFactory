"""Press broad panels into the existing cotton and tuck the rear selvages."""
import json
from pathlib import Path
import numpy as np

def ease(x):
    x=np.clip(x,0,1)
    return x*x*(3-2*x)

def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'627df972d8f213292a5b2e9206d4e4667111340dacbfb5750a81461709f36842')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    crown=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    head=bpy.data.objects['Sikh rider head']
    body=crown.data.shape_keys.key_blocks
    grid=np.array([v.co[:] for v in body[0].data[:175*321]])
    shell=BVHTree.FromPolygons(grid.tolist(),[tuple(p.vertices) for p in crown.data.polygons[:174*320]])
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    origin=np.array([0.,-.08,.57])
    normals=np.array([[-.73,-.35,.58],[.68,-.36,.64],[-.23,-.73,.70],
                      [.07,.71,.70],[-.73,.62,.29],[.76,.58,.30],[-.17,-.12,.98]])
    normals/=np.linalg.norm(normals,axis=1,keepdims=True)
    edge=(grid@normals.T).max(axis=0)-np.array([.105,.112,.12,.09,.09,.073,.042])
    def press(coords):
        ray=coords-origin
        r=np.maximum(1e-6,np.linalg.norm(ray,axis=1))
        dirs=ray/r[:,None]
        dots=dirs@normals.T
        plane_r=np.min(np.where(dots>.1,(edge-origin@normals.T)/np.maximum(.1,dots),9),axis=1)
        draw=np.minimum(.16,np.maximum(0.,r-plane_r)*.90)
        draw*=ease((coords[:,2]-.45)/.35)
        for ix in np.where(draw>.001)[0]:
            direction=dirs[ix]
            hit=skin.ray_cast(Vector(origin+3.8*direction),Vector(-direction),4.)[0]
            if hit is not None:
                draw[ix]=min(draw[ix],max(0.,r[ix]-np.dot(np.array(hit)-origin,direction)-.029))
        return -draw[:,None]*dirs
    movement=press(grid)
    movement*=ease(np.repeat(np.arange(175),321)/10)[:,None]
    for key in body:
        v=np.array([p.co[:] for p in key.data],dtype='f')
        v[:len(grid)]+=movement
        key.data.foreach_set('co',v.ravel())
    v=np.array([p.co[:] for p in body[0].data],dtype='f')
    crown.data.vertices.foreach_set('co',v.ravel());crown.data.update()
    cap=bpy.data.objects['Pagg | folded top return']
    top=v[174*321:175*321-1];center=top.mean(axis=0);center[2]+=.005
    cap.data.vertices.foreach_set('co',np.vstack((top,center)).astype('f').ravel());cap.data.update()
    hidden=0
    for name in ['Pagg | laid outer turn with folded selvage','Pagg | undercrossing rear turn']:
        obj=bpy.data.objects[name];mesh=obj.data
        verts=np.array([p.co[:] for p in mesh.vertices]);dirs=verts-origin
        dirs/=np.maximum(.0001,np.linalg.norm(dirs,axis=1))[:,None]
        delta=press(verts)
        # This lower end passes beneath the existing return. Diagonal insertion
        # avoids the hard transverse exposed end previously visible from behind.
        depth=ease((dirs[:,1]+.15*dirs[:,0]+.13)/.49)*ease((1.24-verts[:,2])/.52)
        for ix in np.where(depth>.001)[0]:
            ray=dirs[ix]
            hit=shell.ray_cast(Vector(origin+ray*3.8),Vector(-ray),4)[0]
            if hit is None:continue
            distance=np.dot(verts[ix]-np.array(hit),ray)
            delta[ix]-=depth[ix]*max(0.,distance+.058)*ray
            if distance>0 and depth[ix]>.96:hidden+=1
        mesh.vertices.foreach_set('co',(verts+delta).astype('f').ravel());mesh.update()
    # Reduce the contrast of the tan woven edge only. The adjacent blue cotton
    # and the rider's skin use separate texels/materials.
    nodes=crown.data.materials[0].node_tree.nodes
    image=next(node.image for node in nodes if node.type=='TEX_IMAGE' and Path(node.image.filepath).name=='worn-indigo.png')
    width,height=image.size
    px=np.empty(width*height*4,dtype='f');image.pixels.foreach_get(px)
    rgb=px.reshape(height,width,4)[:,:,:3];r,g,b=rgb.transpose(2,0,1)
    xs=np.arange(width)[None,:]/width;ys=np.arange(height)[:,None]/height
    warm=ease((r-1.3*b-.018)/.11)*ease((.13-np.abs(xs-.40))/.06)*(1-ease((ys-.2)/.12))
    if warm.max()>.5:
        target=np.array([np.median(c[warm>.5]) for c in (r,g,b)])
        rgb+=(warm[:,:,None]*(.44*(target-rgb)-rgb*np.array([.053,.074,.083]))).astype('f')
        image.pixels.foreach_set(px);image.update();image.pack()
    bpy.context.view_layer.update()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text())
    proof.update(parent=parent.parent.name,pressed_surface_vertices=int((np.linalg.norm(movement,axis=1)>.006).sum()),
                 first_hem_shift=float(np.abs(movement[:321]).max()),rear_lap_seated_vertices=hidden,
                 warm_brow_texels=int((warm>.5).sum()))
    assert proof['pressed_surface_vertices']>1000 and hidden>35 and proof['first_hem_shift']==0
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
