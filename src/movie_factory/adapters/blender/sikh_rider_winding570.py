"""Build an overlapping continuous cotton strip around the retained turban support."""
import json
import numpy as np

PARENT_HASH = '5345d4ff2a6293568e91991b6099840a7097349afb10ca45b89163e378b69ad4'
COLUMNS = 320
ROWS = 175


def winding(grid, start):
    """Sample a single bias-wound ribbon. Consecutive revolutions overlap in breadth."""
    length = COLUMNS * 6
    step = np.arange(length + 1)
    u = step[:, None] / COLUMNS
    j = (step + 12) % COLUMNS
    t = np.linspace(0, 1, 19)[None, :]
    angle = j[:, None] * (2 * np.pi / COLUMNS)
    height = (u - .73 + 1.38 * t) / 6
    # Change course at the temples. The outer courses climb toward the front crest.
    inside=np.clip(height,0,1)
    # Successive bias passes ascend from opposite temples. Their visible edges
    # cross at the front and nape, instead of circling the head on latitudes.
    height += (.16*np.sin(np.pi*(u-.45)) + .13*np.sin(angle-1.75))*np.sin(np.pi*inside)
    floor=start[j,None]/(ROWS-1)
    row = (floor+(1-floor)*np.clip(height,0,1))*(ROWS-1.001)
    # Coordinates of the two edges of the foreground diagonal in the
    # registered cloth chart. Reserve this uninterrupted span for one pass.
    def ramp(value):
        v=np.clip(value,0,1)
        return v*v*(3-2*v)
    low=np.interp(j,[84,116,144,157,165,175,190,209,225,255],[3,4,8,24,56,103,146,166,144,91])[:,None]
    high=np.interp(j,[84,116,130,145,157,174,191,209,225,255],[8,23,47,89,135,163,171,174,166,124])[:,None]
    sector=ramp((j[:,None]-91)/23)*ramp((248-j[:,None])/28)
    hero=(np.floor(u)==3)
    anchor=sector*hero
    row=(1-anchor)*row+anchor*np.maximum(start[j,None],low+(high-low)*t)
    row=np.clip(row,0,ROWS-1.001)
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
    relief = .001 + .003*u + .006*(1-t) + .004*np.exp(-((t-.12)/.10)**2)
    relief = relief + .003*np.sin(5*np.pi*t + .8*np.sin(angle))*(np.sin(np.pi*t)**2)
    fade = np.clip(height/.016,0,1)*np.clip((1-height)/.045,0,1)
    overlap=sector*ramp((row-low+2)/6)*ramp((high+2-row)/6)
    relief=relief*(1-1.8*overlap*(~hero))+.006*overlap*hero
    # Return the end under the upper folds instead of leaving a peaked flap.
    crown_tuck=ramp((row-147)/22)*ramp((u-4.5)/.7)
    relief=relief*(1-crown_tuck)-.008*crown_tuck
    vertices = position + at(normals)*(fade*relief)[:,:,None]
    a,k = np.nonzero((height[:-1,1:]>0)&(height[:-1,:-1]<1))
    v=a*len(t[0])+k
    faces=np.column_stack([v,v+len(t[0]),v+len(t[0])+1,v+1])
    uv=np.stack([np.broadcast_to(j[:,None]/320*.8,row.shape),row/(ROWS-1)],axis=-1)
    return vertices.reshape(-1,3),faces,uv.reshape(-1,2)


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
    guide=root/'results/sikh570-winding/final-course.npz'
    h.checked(guide,'71ac58b5f2e2ba4232be358235fa80bf1793bff19474adb2f57bbffd2488002d')
    with np.load(guide,allow_pickle=False) as data:
        tip=data['tip']
        start=data['start']
    if tip.shape!=(320,3) or start.shape!=(320,) or not np.isfinite(tip).all() or not np.isfinite(start).all():
        raise ValueError('INVALID_REGISTERED_WINDING')
    back_angle=(np.arange(COLUMNS)+COLUMNS/2)%COLUMNS-COLUMNS/2
    rear=np.exp(-(back_angle/46)**2)
    tip[:,2]-=.085*rear
    tip[:,1]+=.028*rear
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
    # Turn the temple facing upward behind its sewn edge. The earlier flat
    # interior panel was exposed between the folded exterior and the sideburn.
    across=np.linspace(0,1,len(underside))[:,None]
    j=np.arange(COLUMNS)
    near=np.exp(-((j-86)/24)**4)+.55*np.exp(-((j-223)/24)**4)
    underside[:,:,2]+=.13*near*np.sin(across*np.pi*.70)
    underside[:,:,0]+=.045*np.exp(-((j-86)/24)**4)*across
    lining.data.vertices.foreach_set('co',underside.ravel())
    lining.data.update()
    verts,faces,coords=winding(grid+change,start)
    mesh=bpy.data.meshes.new('Continuous six-turn cotton weave')
    mesh.from_pydata(verts.tolist(),[],faces.tolist())
    mesh.update()
    strip=bpy.data.objects.new('Pagg | continuous outer bias winding',mesh)
    bpy.context.collection.objects.link(strip)
    strip.parent=crown
    mesh.materials.append(crown.data.materials[0])
    # Reuse the material-space indigo dye on the physical strip. The 0.8 seam
    # is the atlas boundary to the free panel and must never interpolate across.
    uv=mesh.uv_layers.new(name='Registered cotton weave')
    loops=np.array([v.vertex_index for v in mesh.loops]).reshape(-1,4)
    chart=coords[loops].copy()
    crossing=np.ptp(chart[:,:,0],axis=1)>.4
    chart[:,:,0]+=np.where(crossing[:,None] & (chart[:,:,0]<.1),.8,0.)
    chart[:,:,0]=np.minimum(.7998,chart[:,:,0])
    uv.data.foreach_set('uv',chart.astype('f').ravel())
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
