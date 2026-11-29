"""Build the lower beard entirely from physical hairs rooted on the fitted face."""
import numpy as np


def build(bpy, head):
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    proxy=bpy.data.objects['Beard | two-view reference volume']
    grid=np.array([v.co[:] for v in proxy.data.vertices]).reshape(164,257,3)
    for ob in bpy.context.scene.objects:
        if ob.name.startswith('Beard |') and not ob.name.endswith(('individual sideburn follicles','tapered sublabial growth')):
            ob.hide_render=True
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    groom=bpy.data.curves.new('Uncut beard | rooted strands','CURVE')
    groom.dimensions='3D';groom.bevel_depth=.0028;groom.bevel_resolution=0
    obj=bpy.data.objects.new('Beard | uncut three-dimensional locks',groom)
    bpy.context.scene.collection.objects.link(obj);obj.parent=head
    for value in [.008,.012,.017,.024,.034,.047,.064]:
        mat=bpy.data.materials.new('Facial hair | fibre pigment');mat.use_nodes=True
        sh=mat.node_tree.nodes['Principled BSDF'];sh.inputs['Base Color'].default_value=(value,value*.79,value*.65,1)
        sh.inputs['Roughness'].default_value=.73;sh.inputs['Specular IOR Level'].default_value=.17;groom.materials.append(mat)
    rng=np.random.default_rng(556170)
    t=np.linspace(0,1,34);ones=np.ones(len(t))
    def sample(row,a):
        jj=np.clip(row*163,0,162.99);kk=np.clip((a+np.pi)*256/(2*np.pi),0,255.99)
        j=jj.astype(int);k=kk.astype(int);f=(jj-j)[:,None];g=(kk-k)[:,None]
        return (1-f)*((1-g)*grid[j,k]+g*grid[j,k+1])+f*((1-g)*grid[j+1,k]+g*grid[j+1,k+1])
    centers=grid[:,:,1].mean(1)
    for group in range(1500):
        az=rng.uniform(-2.97,2.97);front=max(0,np.cos(az))
        root=np.clip(.08+.22*front**3+rng.normal(0,.037),.02,.41)
        volume=rng.uniform(.33,1.0)
        # Shorter outgoing cheek locks overlap long lower-jaw locks. The tips
        # of the long groups remain spread; a single shared tip reads as a V.
        end=rng.uniform(.67,.97) if group%4 else rng.uniform(.52,.77)
        drift=rng.normal(0,.125);phase=rng.uniform(-np.pi,np.pi)
        amplitude=rng.uniform(.055,.225);frequency=rng.uniform(5,12)
        dark=int(np.clip(np.rint(rng.normal(2.5,1.3)),0,5))
        for child in range(37):
            r=np.clip(root+rng.normal(0,.016),.01,.43)
            last=np.clip(end+rng.normal(0,.026),r+.19,.993)
            row=r+(last-r)*t
            azimuth=az+drift*t+amplitude*np.sin(frequency*t+phase)*np.minimum(1,t*3)
            azimuth+=rng.normal(0,.025)+rng.normal(0,.035)*t
            p=sample(row,azimuth)
            influence=np.minimum(1,t*3)
            rad=volume+rng.normal(0,.035)
            p[:,0]*=1-(1-rad)*.37*influence
            center=centers[np.minimum(163,(row*163).astype(int))]
            p[:,1]+=influence*(center-p[:,1])*(1-rad)*.45
            p[:,1]+=.055*front**2*np.exp(-((row-.44)/.12)**2)
            spin=phase+t*frequency+rng.normal(0,.22)
            p[:,0]+=.017*influence*np.cos(spin);p[:,1]+=.013*influence*np.sin(spin)
            p[:,2]-=t**2*(rng.uniform(.07,.14)+.06*front)
            seed=Vector(p[0]);near,n,_,_=skin.find_nearest(seed)
            if near is None:continue
            p+=np.outer(np.clip(1-t/.43,0,1)**2,np.array(near+n*.001)-p[0])
            sp=groom.splines.new('POLY');sp.points.add(len(t)-1)
            sp.points.foreach_set('co',np.column_stack([p,ones]).astype('f').ravel())
            sp.points.foreach_set('radius',(rng.uniform(.69,1.12)*np.minimum(1,.24+t*12)*(1-t**3)).astype('f'))
            sp.material_index=int(np.clip(dark+rng.choice([-1,0,0,0,1]),0,6))
    return dict(reference_volume=True,opaque_lower_shells=0,rooted_fibres=len(groom.splines))


def blend(bpy, head, root, h, geometry):
    """Separate the short rooted cheek and underlip growth from the free lengths."""
    import json
    view=root/'.runtime/factory-native/sikh552-rider-face-turban-c163-jawfall163-sideburn-under-wrap/frames.json'
    h.checked(view,'230eb9ce847139284d6bffd954b49f08419a5df2eb5e0a45b414c955add7cb54')
    cam=np.array(json.loads(view.read_text())['frames'][0]['camera_matrix']);world=np.array(head.matrix_world)
    scale=768/(2.15*1.15)
    def pixels(points):
        p=points[:,:3].copy();p[:,0]=-abs(p[:,0])
        proj=(p@world[:3,:3].T+world[:3,3]-cam[:3,3])@cam[:3,:3]
        return 384+scale*proj[:,0],384-scale*proj[:,1]
    def roots(x):
        return np.interp(x,[400,427,449,472,506,546,587,606,626,649],[399,374,352,367,382,399,417,423,410,387])
    obj=bpy.data.objects['Beard | uncut three-dimensional locks'];rng=np.random.default_rng(556171)
    t=np.linspace(0,1,34);dt=np.clip((t-.20)/.65,0,1)
    old_grid=bpy.data.objects['Beard | two-view reference volume']
    grid=np.array([v.co[:] for v in old_grid.data.vertices]).reshape(164,257,3)
    lip_z=np.median(grid[50,:,2]);chin_z=np.median(grid[78,:,2])
    for i,sp in enumerate(obj.data.splines):
        if i%37==0:
            phase=rng.uniform(0,np.pi*2);curl=rng.uniform(.018,.060);freq=rng.uniform(7,17)
        co=np.empty((34,4),'f');sp.points.foreach_get('co',co.ravel())
        x,y,z=co[:,:3].T.copy();px,py=pixels(co)
        above=py-roots(px)
        behind=np.interp(py,[300,340,365,386,410,445,475,505],[446,445,434,420,413,404,395,387])
        side=np.clip((abs(x)-.30)/.12,0,1)*np.clip((675-px)/42,0,1)
        limit=np.clip((above-rng.uniform(-5,14))/25,0,1)*np.clip((px-behind-2)/19,0,1)
        rad=np.empty(34,'f');sp.points.foreach_get('radius',rad)
        rad*=1-side*(1-limit)
        central=np.exp(-(abs(x)/.32)**4)
        rad*=1-central*(1-np.clip((lip_z-z)/max(.06,lip_z-chin_z),0,1))
        co[:,1]+=.095*central*np.exp(-((z-chin_z)/.24)**2)
        # A shared lock can turn without each child following an identical sine.
        rot=phase+freq*t+rng.normal(0,.40)
        co[:,0]+=curl*np.sin(rot)*dt;co[:,1]+=curl*.75*np.cos(rot)*dt
        co[:,2]-=dt*.025*np.sin(rot)
        end=(rng.uniform(-.055,.075)+.065*np.clip(abs(x[-1])/.43,0,1))
        co[:,2]+=dt**2*end
        sp.points.foreach_set('co',co.ravel());sp.points.foreach_set('radius',rad)
    # Use the same C166 shallow growth for the first transition only. All of
    # the freely hanging beard remains composed of independent physical hairs.
    for name in ('Beard | follicle-rooted cheek growth','Beard | registered rooted waves','Beard | independent tapered ends'):
        part=bpy.data.objects[name];part.hide_render=False
        p,counts=geometry.surface(part);px,py=pixels(p)
        end=roots(px)+61;coverage=np.clip((end-py)/33,0,1)*np.clip((abs(p[:,0])-.22)/.14,0,1)
        if counts is not None:
            off=0
            for sp,n in zip(part.data.splines,counts):
                r=np.empty(n,'f');sp.points.foreach_get('radius',r);sp.points.foreach_set('radius',(r*coverage[off:off+n]).astype('f'));off+=n
        else:
            mesh=part.data;attr=mesh.attributes.new('Short cheek fall','FLOAT','POINT');attr.data.foreach_set('value',coverage.astype('f'))
            for slot,mat in enumerate(list(mesh.materials)):
                if mat is None:continue
                mat=mat.copy();mesh.materials[slot]=mat
                sh=mat.node_tree.nodes.get('Principled BSDF')
                if sh is None:continue
                nt=mat.node_tree;sock=sh.inputs['Alpha'];prev=sock.links[0].from_socket if sock.links else None
                att=nt.nodes.new('ShaderNodeAttribute');att.attribute_name=attr.name
                mul=nt.nodes.new('ShaderNodeMath');mul.operation='MULTIPLY'
                if prev:nt.links.new(prev,mul.inputs[0])
                else:mul.inputs[0].default_value=sock.default_value
                nt.links.new(att.outputs['Fac'],mul.inputs[1]);nt.links.new(mul.outputs[0],sock)
    return dict(reference_volume=True,rooted_fibres=len(obj.data.splines),opaque_lower_shells=0,short_cheek_transition=True)
