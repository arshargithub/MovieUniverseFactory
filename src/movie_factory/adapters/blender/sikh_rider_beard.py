"""Broaden the lower jaw growth and groom coherent, irregular locks on the fitted volume."""
from math import cos, pi, sin
from random import Random

SOURCE = '.runtime/factory-native/sikh552-rider-face-turban-c17-temple-dress/scene.blend'
SHA = 'b34f1a858261ef290671b91a364c78c23d29a3d564384ee97dbb57fc591f7d3c'


def smooth(t):
    t = max(0., min(1., t))
    return t*t*(3.-2.*t)


def sculpt(x,y,z):
    free = smooth((-.52-z)/1.02)
    side = smooth((abs(x)-.10)/.46)
    # The growth still falls from the cheek. The outer lower locks reach
    # nearly as low as the chin locks instead of meeting in a single point.
    return (x*(1.+.26*free),y-.015*free,z+free*(.105-.37*side))


def captured_section(head,crown,graph):
    import numpy as np
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    skin=BVHTree.FromObject(head,graph)
    points=[v.co.copy() for v in crown.data.vertices[:175*321]]
    faces=[tuple(f.vertices) for f in crown.data.polygons[:174*320]]
    outside=BVHTree.FromPolygons(points,faces)
    cover=crown.data.shape_keys.key_blocks['Cover tucked above left ear']
    start=175*321
    terminal=[]
    # Seat the folded tip between the fitted scalp and the crown. Determine
    # the space from both surfaces in the actual asset, sampling each vertex.
    for j in range(65,77):
        strength=smooth((j-65)/8.)
        for k in range(11):
            idx=start+j*11+k;p=cover.data[idx].co.copy()
            origin=Vector((3,p.y,p.z));direction=Vector((-1,0,0))
            inner=skin.ray_cast(origin,direction,5)[0];outer=outside.ray_cast(origin,direction,5)[0]
            if inner is None or outer is None:continue
            gap=outer.x-inner.x
            if gap<.016:continue
            # Most of the tip sits against the inside of the outer cotton.
            # No intersecting skull is accepted as a substitute for a tuck.
            target=outer.x-min(.023,gap*.40)
            p.x=(1-strength)*p.x+strength*target;cover.data[idx].co=p
            if j>=73:terminal.append(dict(row=j,col=k,head=list(inner),cloth=list(p),crown=list(outer)))
    if len(terminal)<33 or min(p['cloth'][0]-p['head'][0] for p in terminal)<=0:raise ValueError('RIDER_TUCK_SECTION_NO_SPACE')
    # Accurate traces of all three surfaces at a single common depth. The
    # terminal strip has its own open boundary; use only the terminal faces.
    cover_tree=BVHTree.FromPolygons([v.co.copy() for v in cover.data[start:]],[(11*j+k,11*(j+1)+k,11*(j+1)+k+1,11*j+k+1) for j in range(64,76) for k in range(10)])
    target=next(p['cloth'] for p in terminal if p['row']==74 and p['col']==5)
    lines=[]
    for z in np.linspace(target[2]-.23,target[2]+.20,210):
        origin=Vector((3,target[1],z));direction=Vector((-1,0,0));row={'z':z}
        for name,tree in (('skin',skin),('cotton',cover_tree),('crown',outside)):
            v=tree.ray_cast(origin,direction,5)[0];row[name]=v.x if v is not None else None
        lines.append(row)
    return dict(terminal=terminal,section=lines,plane_y=target[1],probe=target)


def build(out,root,parent,control,h):
    import bpy,numpy as np
    if parent!=(root/SOURCE).resolve(strict=True):raise ValueError('RIDER_BEARD_PARENT')
    h.checked(parent,SHA)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('RIDER_BEARD_DRIVER')
    head=bpy.data.objects['Sikh rider head'];beard=bpy.data.objects['Beard | cheek, jaw and moustache growth'];crown=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    grid=np.array([sculpt(*v.co) for v in beard.data.vertices]);beard.data.vertices.foreach_set('co',grid.astype('float32').ravel());beard.data.update();grid=grid.reshape(175,321,3)
    old=bpy.data.objects['Beard | loose curl ends']
    for strand in old.data.splines:
        for p in strand.points:
            x,y,z,w=p.co;p.co=(*sculpt(x,y,z),w)
    data=bpy.data.curves.new('Wavy jaw locks','CURVE');data.dimensions='3D';data.resolution_u=1;data.bevel_depth=.003;data.bevel_resolution=0
    obj=bpy.data.objects.new('Beard | layered jaw locks',data);bpy.context.scene.collection.objects.link(obj);obj.parent=beard
    for color in ((.008,.006,.004),(.017,.011,.008),(.031,.022,.016),(.055,.038,.027)):
        m=bpy.data.materials.new('Jaw growth | natural pigment');m.use_nodes=True;sh=m.node_tree.nodes['Principled BSDF'];sh.inputs['Base Color'].default_value=(*color,1);sh.inputs['Roughness'].default_value=.72;sh.inputs['Specular IOR Level'].default_value=.12;data.materials.append(m)
    rng=Random(55218)
    # Neighbouring hairs share a wave and part into smaller tips. The sheet
    # beneath is the dark hair interior; free curls keep their outer breadth.
    for group in range(235):
        col=rng.uniform(67,253);root=rng.uniform(25,110);length=rng.uniform(24,66)
        phase=rng.uniform(0,2*pi);amp=rng.uniform(2.4,5.5);sweep=rng.uniform(-4,4);wavelength=rng.uniform(5.6,9.8);lift=rng.uniform(.029,.078)
        if root>86 and abs(col-160)<30:root-=24
        tip_floor=rng.uniform(15,30);drift=rng.uniform(-.035,.035)
        for _ in range(28):
            offset=rng.gauss(0,1.0);phase_offset=rng.gauss(0,.22);r=root+rng.gauss(0,2);l=length*rng.uniform(.84,1.16);scatter=rng.uniform(-1.9,1.9);seed=rng.uniform(0,2*pi)
            sp=data.splines.new('POLY');sp.points.add(18);sp.material_index=rng.choices(range(4),(.34,.46,.17,.03))[0]
            for i,pt in enumerate(sp.points):
                t=i/18.;row=r-l*t;floor=max(tip_floor,row);j=int(floor);fv=floor-j
                colf=col+offset+sweep*t+amp*sin(t*wavelength+phase+phase_offset)*smooth(t*4)+scatter*t*t+.33*sin(15*t+seed)*t
                k=int(colf);u=colf-k;a=(colf/160.-1)*pi
                v=(1-fv)*((1-u)*grid[j,k]+u*grid[j,k+1])+fv*((1-u)*grid[j+1,k]+u*grid[j+1,k+1]);x,y,z=v
                outwards=.002+lift*sin(t*pi*.85)+.010*t*sin(t*wavelength+phase+.7)
                x+=sin(a)*outwards+drift*t*t;y-=cos(a)*outwards;z+=min(0,row-tip_floor)*.0095
                pt.co=(x,y,z,1);pt.radius=(.50+.49*smooth(5*t))*(1-.95*t*t)
    graph=bpy.context.evaluated_depsgraph_get();cross=captured_section(head,crown,graph);crown.data.update();bpy.context.view_layer.update()
    proof=dict(parent=SHA,lock_groups=235,locks_fibres=len(data.splines),**cross)
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy));h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
