"""True volumetric hanging fibres over a shorter undercoat. Tips have independent depth and length."""
import json
import numpy as np

def ease(v):
    t=np.clip(v,0,1)
    return t*t*(3-2*t)

def groom(bpy,head,root,geo):
    scale=768/(3.82*1.15)
    front,side=[np.asarray(json.loads((root/f'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-{p}/frames.json').read_text())['frames'][0]['camera_matrix']) for p in ('front','profile')]
    axes=np.array([front[:3,0],side[:3,0],-front[:3,1]])
    origin=np.array([384-front[:3,3]@axes[0]*scale,239-side[:3,3]@axes[1]*scale,384-front[:3,3]@axes[2]*scale])
    H=np.asarray(head.matrix_world)
    inv=np.linalg.inv(axes).T/scale
    def native(xsy):
        return ((xsy-origin)@inv-H[:3,3])@np.linalg.inv(H[:3,:3]).T

    # Retain a connected, optically deep undercoat at the collar and neck.
    # Its free length finishes inside the outer fibres everywhere.
    for ob in list(bpy.context.scene.objects):
        if ob.hide_render or ob.type not in ('MESH','CURVE') or not ob.name.startswith('Beard |'):continue
        pts,ct=geo.surface(ob)
        T=np.asarray(ob.matrix_world)
        v=(pts[:,:3]@T[:3,:3].T+T[:3,3])@axes.T*scale+origin
        x,s,y=v.T
        k=ease((y-551)/100)
        dx=-.11*(x-380)*k;ds=-.18*(s-128)*k
        dy=-(22 if ct is None else 18)*k
        delta=np.stack([dx,ds,dy],axis=-1)@inv
        pts[:,:3]+=delta@np.linalg.inv(T[:3,:3]).T
        geo.assign(ob,pts,ct)

    curve=bpy.data.curves.new('Unshorn hair | individually tapered lower lengths','CURVE')
    curve.dimensions='3D';curve.bevel_depth=.0026;curve.bevel_resolution=0
    obj=bpy.data.objects.new('Beard | hanging wavy lower growth',curve)
    bpy.context.scene.collection.objects.link(obj);obj.parent=head
    for v in [.009,.016,.024,.034,.048,.065,.087]:
        m=bpy.data.materials.new('Unshorn lower hair | warm charcoal');m.use_nodes=True
        bs=m.node_tree.nodes['Principled BSDF']
        bs.inputs['Base Color'].default_value=(v,.83*v,.72*v,1)
        bs.inputs['Roughness'].default_value=.72;bs.inputs['Specular IOR Level'].default_value=.18
        bs.inputs['Sheen Weight'].default_value=.09
        curve.materials.append(m)
    # Source study free-edge contours, in the registered front and side cameras.
    front_x=[218,235,247,257,274,294,311,332,351,379,403,424,449,471,490,504,517,535]
    front_y=[503,547,578,596,625,650,665,678,683,691,689,680,669,652,631,600,560,502]
    side_x=[22,30,37,44,52,65,81,97,111,128,145,162,180,197,216,238,257]
    side_y=[478,530,565,584,597,607,613,611,604,599,589,575,555,531,501,452,401]
    rng=np.random.default_rng(208562)
    count=0
    t=np.linspace(0,1,33);fade=ease(t/.28)
    for wisp in range(1000):
        angle=rng.uniform(-np.pi,np.pi);r=rng.uniform(.19,1.06)**.62
        sn,cs=np.sin(angle),np.cos(angle)
        # The roots enter the existing facial coat. The forward, side and inner
        # lengths finish at different heights; none are swept into a single plane.
        ex=380+125*r*sn;es=128-90*r*cs
        tip=min(np.interp(ex,front_x,front_y),np.interp(es,side_x,side_y)+68)
        tip+=rng.normal(-1.4,4.3)
        start=max(527,tip-rng.uniform(71,143))
        if tip<start+23:continue
        rx=380+np.interp(start,[525,570,610],[139,134,126])*sn*min(1.0,r*1.25)
        rs=133-np.interp(start,[525,570,610],[96,94,87])*cs*min(1.0,r*1.25)
        phase=rng.uniform(0,6.283);freq=rng.uniform(4.3,10.5);amp=rng.uniform(2.5,8)
        curl=phase+t*freq
        base=np.column_stack([rx+(ex-rx)*t,rs+(es-rs)*t,start+(tip-start)*t])
        # Width, plane and frequency vary by naturally neighbouring locks.
        tangent=np.array([cs,sn]);radial=np.array([sn,-cs])
        base[:,:2]+=amp*fade[:,None]*(np.sin(curl)[:,None]*tangent+.58*np.cos(curl)[:,None]*radial)
        base[:,:2]+=(5*np.sin(np.pi*t))[:,None]*radial
        hook=ease((t-.77)/.23)
        arc=hook*rng.uniform(.75,2.75)
        bend=rng.uniform(1.3,4.1)
        base[:,:2]+=(bend*np.sin(arc))[:,None]*(tangent if rng.random()<.5 else -tangent)
        base[:,2]-=bend*(1-np.cos(arc))
        for j in range(rng.integers(10,22)):
            spread=rng.normal(0,2.7);p=rng.normal(phase,.65);f=freq+rng.normal(0,1.35)
            end=rng.normal(-.4,4.2);a=rng.uniform(.5,2.7)
            q=base.copy();q[:,2]+=end*t**1.4
            q[:,:2]+=(spread+a*np.sin(p+f*t))[:,None]*tangent+(rng.normal(0,1.8)+a*.68*np.cos(p+f*t))[:,None]*radial
            q[:,:2]+=ease((t-.67)/.33)[:,None]*rng.normal(0,2,2)
            strand=curve.splines.new('POLY');strand.points.add(len(t)-1)
            strand.points.foreach_set('co',np.column_stack([native(q),np.ones(len(t))]).astype('f').ravel())
            rad=rng.uniform(.49,1.04)*(.65+.35*ease(t/.21))*(1-.98*ease((t-.58)/.42))
            strand.points.foreach_set('radius',rad.astype('f'))
            strand.material_index=int(np.clip(round(rng.normal(2.55,1.28)),0,6))
            count+=1
    return {'independent_lower_lengths':count,'shorter_undercoat':True}
