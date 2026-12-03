"""Dress the loose lower beard under its covering and fit cotton over the posed jaw."""
import numpy as np

def ease(v):
    t=np.clip(v,0.,1.)
    return t*t*(3.-2.*t)

def tuck_hair(bpy,crown,key,*,fold_ends=False):
    from mathutils import Vector
    # Lattice strength follows the existing covering slider. The bare actor
    # has the original groom, including the ends, at strength zero.
    data=bpy.data.lattices.new('Lower beard caught inside the shamla')
    data.points_u=7;data.points_v=7;data.points_w=9
    cage=bpy.data.objects.new('Wardrobe | soft beard dressing',data)
    bpy.context.scene.collection.objects.link(cage)
    cage.parent=crown
    low=np.array([-1.3,-1.85,-2.35]);high=np.array([1.3,.65,.50])
    local=np.asarray([p.co[:] for p in data.points])
    scale=(high-low)/np.ptp(local,axis=0)
    origin=low-local.min(0)*scale
    cage.location=origin.tolist();cage.scale=scale.tolist()
    for p,pt in zip(data.points,local):
        x,y,z=origin+pt*scale
        lower=ease((-.19-z)/1.35)
        # Roots and cheek line stay in place. Loose ends fold upward and
        # toward the throat under the fabric, with less lateral volume.
        move=np.array([-.23*x*lower,(.11-.14*y)*lower,.55*lower])
        if fold_ends:
            bend=ease((-.12-z)/1.08)
            move+=np.array([-.09*x*bend,(.14-.08*y)*bend,.36*bend])
        p.co_deform=pt+move/scale
    cage.hide_render=True;cage.hide_set(True)
    objects=[]
    for ob in bpy.context.scene.objects:
        if ob.hide_render or not ob.name.startswith('Beard |'):continue
        mod=ob.modifiers.new('Yield to wrapped cotton','LATTICE');mod.object=cage
        driver=mod.driver_add('strength').driver;driver.type='AVERAGE'
        var=driver.variables.new();var.type='SINGLE_PROP';var.targets[0].id_type='KEY';var.targets[0].id=crown.data.shape_keys
        var.targets[0].data_path=key.path_from_id('value')
        objects.append(ob.name)
    return objects

def shape(panel,angles,heights,rad):
    out=panel.copy()
    rad=np.maximum.reduce([np.roll(rad,(i,k),(0,1)) for i in (-1,0,1) for k in (-1,0,1)])
    def sample(aa,zz):
        xx=np.interp(aa,angles,np.arange(len(angles)));yy=np.interp(zz,heights,np.arange(len(heights)))
        i=xx.astype(int).clip(0,len(angles)-2);k=yy.astype(int).clip(0,len(heights)-2)
        u=xx-i;v=yy-k
        return (1-v)*((1-u)*rad[k,i]+u*rad[k,i+1])+v*((1-u)*rad[k+1,i]+u*rad[k+1,i+1])
    u=np.linspace(0,1,panel.shape[1]);j0=12
    for j in range(j0+1,len(panel)):
        t=(j-j0)/(len(panel)-1-j0)
        a0=np.interp(t,[0,.18,.5,.8,1],[-1.32,-.92,0.,.98,1.62])
        angle=a0-.19*(1-u)*ease(t/.8)
        height=.115+.09*np.sin(angle)+.32*ease((t-.74)/.26)
        def pose(span):
            z=height-span*(1-u)
            lower=ease((-.20-z)/1.25)
            half=.83-.17*lower;depth=1.14-.22*lower
            floor=1/np.sqrt((np.sin(angle)/half)**2+(np.cos(angle)/depth)**2)
            radius=np.maximum(floor,sample(angle,z))
            # Several soft returns with a bias toward the receiving ear.
            wrinkle=.022+.075*(.5+.5*np.cos(5.1*np.pi*(u-.14*t+.025*np.sin(4*t))))**2
            rr=radius+wrinkle
            natural=np.c_[rr*np.sin(angle),-rr*np.cos(angle),z]
            hold=ease((t-.76)/.24)*ease((u-.63)/.17)
            return natural*(1-hold[:,None])+panel[j]*hold[:,None]
        lo,hi=.6,2.2
        for _ in range(18):
            m=.5*(lo+hi)
            if np.linalg.norm(np.diff(pose(m),axis=0),axis=1).sum()>2.055:hi=m
            else:lo=m
        weight=ease((j-j0)/13)
        out[j]=panel[j]*(1-weight)+pose(.5*(lo+hi))*weight
    return out
