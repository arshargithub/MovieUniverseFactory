"""Fit one lower face in the perspective of its portrait control."""
import numpy as np

# Pixels of the underside of this man's beard in the 941 by 1671 design.
OUTLINE = np.array([(429,716),(430,727),(432,733),(435,737),(438.5,740),
                    (443,741.4),(447,742.5),(450,742.1),(454,741.3),
                    (458,739.2),(461,736.3),(464,730.5),(466,720)])


def smooth(t):
    t = np.clip(t, 0, 1)
    return t*t*(3-2*t)


def lower_edge(x, y):
    columns = np.arange(429., 466.5, .5)
    edge = np.full(len(columns), np.nan)
    for i, col in enumerate(columns):
        band = y[(abs(x-col)<.72) & (y>711)]
        if len(band)>3:
            edge[i] = np.quantile(band, .985)
    good = np.isfinite(edge)
    if np.count_nonzero(good)<30:
        raise ValueError("Beard projection does not cover the registered cheeks")
    edge = np.interp(columns, columns[good], edge[good])
    delta = np.interp(columns, OUTLINE[:,0], OUTLINE[:,1])-edge
    delta = np.convolve(np.pad(delta,(2,2),mode='edge'),[.08,.22,.4,.22,.08],mode='valid')
    return columns, np.clip(delta,-8,10)


def apply(bpy, scene):
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    from .sikh_crowd_painted_lids import seat_lids
    from .sikh_crowd_physical_face import uniform
    from .sikh_crowd_volumetric_head import attach
    original = scene.frame_current
    scene.frame_set(458)
    face = scene.objects['Lit guard face 8']
    beard = scene.objects['Guard 8 registered dimensional portrait']
    hair = scene.objects['Guard 8 short facial growth']
    cloth = scene.objects['Guard 8 brow-seated approved cloth']
    mount = face.parent
    eyes = sorted((o for o in mount.children if o.name.startswith('Guard sclera')),key=lambda o:o.location.x)
    if len(eyes)!=2 or any(o.hide_render for o in (face,beard,hair,cloth)):
        raise ValueError("The physical face, beard and both eyes must be present")
    for ob in (beard,hair):
        if ob.data.users>1:
            ob.data=ob.data.copy()
    shell=next(o for o in scene.objects['FOOT WARRIOR 8'].children_recursive if o.name.startswith('Fitted head, jaw and tied turban'))
    eye=shell.matrix_world@Vector((0,-.094,.023))
    forward=shell.matrix_world.to_3x3()@Vector((0,-1,0))
    forward.z=0
    origin=eye+forward.normalized()*1.55+Vector((0,0,.02))
    rot=(eye+Vector((0,0,-.115))-origin).to_track_quat('-Z','Y').to_matrix()
    camera=np.array(rot)
    origin=np.array(origin)
    def world(points, mat):
        return np.asarray(points)@mat[:3,:3].T+mat[:3,3]
    def screen(points,mat):
        rays=(world(points,mat)-origin)@camera
        return rays[:,:2]/-rays[:,2,None],rays
    eye_uv,_=screen([o.location[:] for o in eyes],np.array(mount.matrix_world))
    mid=eye_uv.mean(axis=0)
    scale=18/(eye_uv[1,0]-eye_uv[0,0])
    def coords(uv):
        return 447+(uv[:,0]-mid[0])*scale,702-(uv[:,1]-mid[1])*scale
    def geometry(ob):
        return np.array([v.co[:] for v in ob.data.vertices])
    p=geometry(beard)
    mat=np.array(beard.matrix_world)
    cols,dy=lower_edge(*coords(screen(p,mat)[0]))
    def shape(points,mat):
        uv,rays=screen(points,mat)
        x,y=coords(uv)
        change=np.interp(x,cols,dy)*smooth((y-720)/13)
        rays[:,1]+=change*rays[:,2]/scale
        return world(rays@camera.T+origin,np.linalg.inv(mat))
    p=shape(p,mat)
    beard.data.vertices.foreach_set('co',p.astype('f').ravel())
    beard.data.update()
    geom=np.array(hair.matrix_world)
    splines=[s for s in hair.data.splines if len(s.points)]
    bounds=[len(s.points) for s in splines]
    lines=np.array([pt.co[:] for s in splines for pt in s.points],dtype='f')
    lines[:,:3]=shape(lines[:,:3],geom)
    start=0
    for s,n in zip(splines,bounds):
        s.points.foreach_set('co',lines[start:start+n].ravel())
        start+=n
    lids=seat_lids(face,eyes)
    # Real whiskers follow the forward surface at each point. Existing skin
    # supplies the upper lip and the beard supplies the downward-turning ends.
    def surface(ob):
        local=world(world(geometry(ob),np.array(ob.matrix_world)),np.linalg.inv(np.array(mount.matrix_world)))
        return BVHTree.FromPolygons(local.tolist(),[tuple(poly.vertices) for poly in ob.data.polygons])
    skin,fur=surface(face),surface(beard)
    whiskers=bpy.data.curves.new('Descending moustache wings 8','CURVE')
    whiskers.dimensions='3D'
    whiskers.bevel_depth=.00106
    whiskers.bevel_resolution=1
    for i,shade in enumerate((.016,.023,.033,.049)):
        whiskers.materials.append(uniform(bpy,f'Guard eight moustache fibre {i}',(shade,shade*.70,shade*.54),.88,.12))
    rng=np.random.default_rng(8071)
    for sign in (-1,1):
        for k in range(580):
            t=rng.uniform(.05,1)
            x0=sign*(.0015+.022*t)
            z0=-.030-.004*t+rng.normal(0,.00135)
            length=rng.uniform(.014,.022)*(.83+.25*t)
            droop=.009+.010*t+rng.uniform(-.0015,.0015)
            points=[]
            for v in np.linspace(0,1,7):
                x=x0+sign*length*v
                z=z0-droop*v**1.7+.0015*np.sin(np.pi*v)
                hits=[tree.ray_cast(Vector((x,-.6,z)),Vector((0,1,0)))[0] for tree in (skin,fur)]
                depth=[p.y for p in hits if p is not None]
                if not depth:break
                points.append((x,min(depth)-(.0011+.003*np.sin(np.pi*v)),z,1))
            if len(points)!=7:continue
            sp=whiskers.splines.new('POLY');sp.points.add(6);sp.material_index=int(rng.choice(4,p=[.27,.46,.22,.05]))
            for j,co in enumerate(points):
                sp.points[j].co=co
                sp.points[j].radius=(1-.87*j/6)*(.7+.35*t)
    attach(bpy,scene,mount,'Guard 8 swept moustache from upper lip',whiskers)
    scene.frame_set(original)
    return dict(actor=8,landmark_plane='52mm portrait at native 458',eyelid_vertices=lids,
                lower_edge_delta_design_px=[round(float(dy.min()),2),round(float(dy.max()),2)],
                hairs_carried=len(splines),moustache_fibres=len(whiskers.splines))
