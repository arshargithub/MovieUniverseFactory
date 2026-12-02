"""Build an overlapping continuous cotton strip around the retained turban support."""
import json
import numpy as np

PARENT_HASH = '5345d4ff2a6293568e91991b6099840a7097349afb10ca45b89163e378b69ad4'
COLUMNS = 320
ROWS = 175


def winding(grid):
    """Sample a single bias-wound ribbon. Consecutive revolutions overlap in breadth."""
    length = COLUMNS * 6
    step = np.arange(length + 1)
    u = step[:, None] / COLUMNS
    j = (step + 12) % COLUMNS
    t = np.linspace(0, 1, 19)[None, :]
    angle = j[:, None] * (2 * np.pi / COLUMNS)
    height = (u - .73 + 1.38 * t) / 6
    # Change course at the temples. The outer courses climb toward the front crest.
    height += .105 * np.sin(2*np.pi*np.clip(height,0,1)) * np.sin(angle-.32)
    row = np.clip(height, 0, 1) * (ROWS-1.001)
    base = row.astype(int)
    fraction = (row-base)[:,:,None]
    def at(a):
        return a[base,j[:,None]]*(1-fraction) + a[base+1,j[:,None]]*fraction
    position = at(grid)
    around = np.roll(grid,-1,axis=1)-np.roll(grid,1,axis=1)
    normals = np.cross(around,np.gradient(grid,axis=0))
    centre = grid.mean(axis=1)[:,None,:]
    flip = (normals*(grid-centre)).sum(axis=2)<0
    normals[flip] *= -1
    normals /= np.maximum(1.e-8,np.linalg.norm(normals,axis=2,keepdims=True))
    # The newest selvage rolls out over the thinner upper part of its predecessor.
    relief = .012 + .018*(1-t) + .009*np.exp(-((t-.12)/.10)**2)
    relief = relief + .003*np.sin(5*np.pi*t + .8*np.sin(angle))*(np.sin(np.pi*t)**2)
    fade = np.clip(height/.016,0,1)*np.clip((1-height)/.045,0,1)
    vertices = position + at(normals)*(fade*relief)[:,:,None]
    a,k = np.nonzero((height[:-1,1:]>0)&(height[:-1,:-1]<1))
    v=a*len(t[0])+k
    faces=np.column_stack([v,v+len(t[0]),v+len(t[0])+1,v+1])
    return vertices.reshape(-1,3),faces


def build(out,root,parent,control,h):
    import bpy
    h.checked(parent,PARENT_HASH)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:
        raise ValueError('UNTRUSTED_DRIVER')
    bpy.context.scene.frame_set(310)
    crown=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    lining=bpy.data.objects['Pagg | turned temple selvage']
    count=ROWS*(COLUMNS+1)
    keys=crown.data.shape_keys.key_blocks
    vertices=np.array([v.co[:] for v in keys[0].data])
    grid=vertices[:count].reshape(ROWS,COLUMNS+1,3)[:,:COLUMNS].copy()
    j=np.arange(COLUMNS)
    # Leave the brow and back panel anchors in place. Seat the near left tip and
    # let the right one extend downward and out from behind the sideburn.
    left=np.exp(-((j-86)/19)**2)
    right=np.exp(-((j-221)/23)**2)
    tip=np.zeros((COLUMNS,3))
    tip[:,0]=-.053*left + .072*right
    tip[:,2]= .12*left - .145*right
    tip[:,1]=-.038*(left+right)
    change=np.exp(-(np.arange(ROWS)[:,None,None]/34)**2)*tip
    doubled=np.concatenate([change,change[:,:1]],axis=1).reshape(-1,3)
    for key in keys:
        points=np.array([p.co[:] for p in key.data],dtype='f')
        points[:count]+=doubled
        points[count:].reshape(77,11,3)[:]+=np.exp(-(np.arange(77)[:,None,None]/12)**2)*tip[82:93]
        key.data.foreach_set('co',points.ravel())
    crown.data.vertices.foreach_set('co',np.array([v.co[:] for v in keys[0].data],dtype='f').ravel())
    crown.data.update()
    underside=np.array([v.co[:] for v in lining.data.vertices],dtype='f').reshape(-1,COLUMNS,3)
    underside+=np.linspace(1,0,len(underside))[:,None,None]*tip
    lining.data.vertices.foreach_set('co',underside.ravel())
    lining.data.update()
    verts,faces=winding(grid+change)
    mesh=bpy.data.meshes.new('Continuous six-turn cotton weave')
    mesh.from_pydata(verts.tolist(),[],faces.tolist())
    mesh.update()
    strip=bpy.data.objects.new('Pagg | continuous outer bias winding',mesh)
    bpy.context.collection.objects.link(strip)
    strip.parent=crown
    cloth=bpy.data.materials.new('Indigo cotton | matte winding study')
    cloth.use_nodes=True
    shader=cloth.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Base Color'].default_value=(.024,.022,.062,1)
    shader.inputs['Roughness'].default_value=.91
    shader.inputs['Specular IOR Level'].default_value=.17
    mesh.materials.append(cloth)
    for face in mesh.polygons:
        face.use_smooth=True
    evidence=json.loads((parent.parent/'patch-evidence.json').read_text())
    evidence['continuous_winding']=dict(turns=6,vertices=len(verts),faces=len(faces),source=PARENT_HASH)
    h.report(out,'patch-evidence.json',evidence)
    h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root))
    h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
