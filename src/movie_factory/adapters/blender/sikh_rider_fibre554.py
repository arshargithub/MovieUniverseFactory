"""Continuous rooted hair on the fitted actor. The old card wings are feathered out."""
from math import pi,sin,cos
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def ramp(x):
    t=np.clip(x,0.,1.)
    return t*t*(3.-2.*t)

def groom_object(bpy,name,parent,radius):
    data=bpy.data.curves.new(name,'CURVE');data.dimensions='3D';data.bevel_depth=radius;data.bevel_resolution=0
    ob=bpy.data.objects.new(name,data);bpy.context.scene.collection.objects.link(ob);ob.parent=parent
    for i,rgb in enumerate(((.013,.009,.007),(.022,.0145,.010),(.031,.021,.014),(.047,.033,.023),(.065,.044,.027))):
        mat=bpy.data.materials.new('Warm umber fibre '+str(i));mat.use_nodes=True
        bs=mat.node_tree.nodes['Principled BSDF'];bs.inputs['Base Color'].default_value=(*rgb,1)
        bs.inputs['Roughness'].default_value=.59;bs.inputs['Specular IOR Level'].default_value=.28;bs.inputs['Sheen Weight'].default_value=.12
        data.materials.append(mat)
    return data

def strand(data,points,radius,pigment):
    sp=data.splines.new('POLY');sp.points.add(len(points)-1);sp.material_index=int(pigment)
    sp.points.foreach_set('co',np.column_stack((points,np.ones(len(points)))).astype('f').ravel())
    sp.points.foreach_set('radius',np.asarray(radius,'f'))

def lip(bpy,head,beard,rng,variant):
    o=bpy.data.objects['Moustache | upper lip and cheek curls']
    attr=o.data.attributes.new('Central lip pigment','FLOAT','POINT')
    attr.data.foreach_set('value',np.asarray([1-ramp((abs(v.co.x)-.30)/.155) for v in o.data.vertices],'f'))
    nt=o.data.materials[0].node_tree;alpha=nt.nodes['Principled BSDF'].inputs['Alpha']
    old=alpha.links[0].from_socket;m=nt.nodes.new('ShaderNodeMath');m.operation='MULTIPLY';n=nt.nodes.new('ShaderNodeAttribute');n.attribute_name=attr.name
    nt.links.new(old,m.inputs[0]);nt.links.new(n.outputs['Fac'],m.inputs[1]);nt.links.new(m.outputs[0],alpha)
    graph=bpy.context.evaluated_depsgraph_get();skin=BVHTree.FromObject(head,graph);cap=BVHTree.FromObject(beard,graph)
    hair=groom_object(bpy,'Moustache | rooted swept wings',head,.0022)
    t=np.linspace(0,1,16);direction=Vector((0,1,0))
    for side in (-1,1):
        for i in range(790 if variant else 1180):
            root=rng.uniform(.025,.41);zr=-.172-.099*(root/.42)**1.65+rng.normal(0,.027)
            end=min(.644,root+rng.uniform(.13,.36));phase=rng.uniform(0,pi*2)
            x=root+(end-root)*t
            z=zr-(.049+.065*root/.42)*t-.030*np.sin(pi*t)+.033*t*t*np.sin(phase)
            if variant:
                # Local direction starts along the lip arch, then turns down into
                # the cheek. Lateral ends are fine and separated at different depths.
                root=rng.uniform(.14,.43)
                x=root+(rng.uniform(.46,.69)-root)*t
                z=-.19-.115*(x/.43)**1.55-.070*t*t+.037*np.sin(pi*t+phase)*t + rng.normal(0,.020)
            if variant==2:
                # Hairs on the philtrum grow down. Only the inner half sweeps
                # outwards; the hair at the corners falls into the beard.
                root=rng.uniform(.025,.405)
                drift=rng.uniform(.025,.145)
                x=root+drift*t
                z=-.166-.103*(root/.43)**1.35+rng.normal(0,.027)-rng.uniform(.068,.153)*t-.022*np.sin(pi*t)
            pts=[]
            for j,(xx,zz) in enumerate(zip(x,z)):
                ray=Vector((side*xx,-3,zz));hit=skin.ray_cast(ray,direction,5)[0]
                if hit is None:break
                base=hit.y
                mass=cap.ray_cast(ray,direction,5)[0]
                if mass is not None:
                    base+=(min(mass.y,base)-base)*ramp((xx-.36)/.28)*t[j]
                pts.append((side*xx,base-.004-(.019 if variant else .044)*np.sin(pi*.9*t[j]),zz))
            if len(pts)==len(t):strand(hair,pts,(.31+.58*np.sin(pi*.81*t))*(1-.93*t**2),rng.choice(5,p=[.39,.35,.18,.07,.01]))

def grow(bpy,head,beard,variant=0):
    rng=np.random.default_rng(55401)
    lip(bpy,head,beard,rng,variant)
    grid=np.asarray([v.co[:] for v in beard.data.vertices]).reshape(175,321,3)
    # Both the support shell and any old outer fibres withdraw progressively.
    # The material transition sits inside the groom rather than at a row of tips.
    def inset(arr):
        x,y,z=arr[...,0].copy(),arr[...,1].copy(),arr[...,2].copy()
        t=ramp((-.48-z)/1.04)
        arr[...,0]=x*(1.-.25*t);arr[...,1]=y+.135*t;arr[...,2]=z+.32*t
        return arr
    core=inset(grid.copy());beard.data.vertices.foreach_set('co',core.astype('f').ravel());beard.data.update()
    obj=bpy.data.objects['Beard | layered jaw locks'];obj.hide_render=True;obj.hide_viewport=True
    for name in ('Beard | loose curl ends','Beard | follicle-rooted cheek growth'):
        for sp in bpy.data.objects[name].data.splines:
            co=np.empty(len(sp.points)*4,dtype='f');sp.points.foreach_get('co',co);co=co.reshape(-1,4)
            if co[:,2].min()<-.55:
                inset(co);sp.points.foreach_set('co',co.ravel())
    if variant==2:
        # Suppress bright dustlike excursions in the scanned interior.
        tree=beard.data.materials[0].node_tree
        color=tree.nodes['Principled BSDF'].inputs['Base Color']
        original=color.links[0].from_socket
        mix=tree.nodes.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY'
        mix.inputs[0].default_value=.85;mix.inputs[2].default_value=(.17,.15,.13,1)
        tree.links.new(original,mix.inputs[1]);tree.links.new(mix.outputs[0],color)
    hair=groom_object(bpy,'Beard | continuous cheek to tip waves',head,.0029)
    t=np.linspace(0,1,29);sides=0
    for level,n in enumerate((158,108,72)):
        for i in range(n):
            a=-2.65+5.30*(i+rng.uniform(-.43,.43))/n
            k0=160+a*160/pi
            z0=-.59+.25*min(1,abs(a)/1.65)**1.4-rng.uniform(.015,.22)
            if level==1:z0-=rng.uniform(.02,.25)
            if level==2:z0-=rng.uniform(.09,.39)
            end=-1.80+.23*(abs(a)/2.3)**2+.077*sin(5*a+.44)+.046*sin(12.5*a)+rng.uniform(-.13,.08)
            if variant==2:end+=.08*(abs(a)/1.8)**2-.07*np.cos(3.3*a+.8)
            if level==1:end+=rng.uniform(.08,.31)
            if level==2:end+=rng.uniform(.27,.55)
            phase=1.15*sin(2.4*a)+rng.uniform(-1.8,1.8);freq=rng.uniform(6.9,11.2)
            amp=rng.uniform(.040,.098)*(1+.70*variant);lift=rng.uniform(.010,.067)
            drift=rng.uniform(-.085,.09);width=rng.uniform(.025,.061);floor=rng.uniform(27,39)
            nchild=52 if level==0 else 37
            for child in range(nchild):
                col=int(np.clip(round(k0+rng.normal(0,1.7)),0,320))
                mer=grid[int(floor):156,col];mer=mer[np.argsort(mer[:,2])]
                zi=z0+rng.normal(0,.055);ze=end+rng.normal(0,.036);z=zi+(ze-zi)*t
                xy=np.column_stack([np.interp(z,mer[:,2],mer[:,j]) for j in (0,1)])
                drop=np.maximum(0,mer[0,2]-z);xy[:,0]*=1-.32*drop;xy[:,1]+=.11*drop
                if variant==2:
                    xy[:,0]*=1-.13*ramp((-.85-z)/.92)
                    xy[:,1]+=.085*ramp((-.85-z)/.92)
                d=np.array([sin(a),-cos(a)]);tan=np.array([cos(a),sin(a)])
                weight=ramp((-.56-z)/.65)
                ph=phase+rng.normal(0,.14);ag=amp*rng.uniform(.87,1.13)
                u=rng.normal(0,width)*(1.-.65*t);v=rng.normal(0,width*.43)*(1.-.68*t)
                wave=np.sin(ph+freq*t);cross=np.cos(ph+freq*t)
                lateral=weight*(ag*wave+drift*t+u*cos(phase)-v*sin(phase))+.007*np.sin(t*17+ph)
                radial=weight*(lift+(.048+.029*variant)*cross+u*sin(phase)+v*cos(phase))-.018*(1-weight)
                pts=np.column_stack([xy+tan[None,:]*lateral[:,None]+d[None,:]*radial[:,None],z])
                rad=rng.uniform(.68,1.15)*(.35+.65*ramp(t*8))*(1-.93*t**4)
                strand(hair,pts,rad,rng.choice(5,p=[.29,.43,.20,.07,.01]));sides+=1
    if variant:
        for data in (hair,bpy.data.objects['Moustache | rooted swept wings'].data):
            for m in data.materials:
                bs=m.node_tree.nodes['Principled BSDF']
                rgb=bs.inputs['Base Color'].default_value
                bs.inputs['Base Color'].default_value=(rgb[0]*.46,rgb[1]*.45,rgb[2]*.41,1)
                bs.inputs['Sheen Weight'].default_value=.004
                bs.inputs['Roughness'].default_value=.82
                bs.inputs['Specular IOR Level'].default_value=.085
    return dict(continuous_fibres=sides,moustache_fibres=len(bpy.data.objects['Moustache | rooted swept wings'].data.splines))
