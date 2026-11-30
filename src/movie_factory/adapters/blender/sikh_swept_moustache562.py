"""Lay two reference-traced moustache wings on the real fitted lip and cheek surfaces."""
import json
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def build(bpy,head,root,h,geometry,feather=False):
    source=root/'results/sikh562-groom/wing-guide.npz'
    h.checked(source,'a9bcd4dac386a7ec7b50e4bbb225cbf6ab94610378ff869d2ed7d13b547fe382')
    data=np.load(source,allow_pickle=False);alpha,pigment,flow=data['alpha'],data['pigment'],data['flow']
    nr,nc=alpha.shape
    X=np.arange(nc)+286;Y=np.arange(nr)+408
    if feather:
        # Actual exposed lip skin should extend laterally from the central
        # cleft. The sparse edge fibres soften that silhouette at the corners.
        dist=np.abs(X-382)
        cut=np.interp(dist,[0,5,16,32,44,55,96],[.2,.5,3.8,5.2,2.7,.7,0])
        edge=np.clip((data['bottom'][None,:]-3-Y[:,None]-cut[None,:]+1.6)/5.,0,1)
        alpha=alpha*edge*edge*(3-2*edge)
    record=root/'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-front/frames.json'
    h.checked(record,'f0d176f1a8c3409e3deedbe7960d74160ff860ff711fbdf5a02538ce7f280ec5')
    cam=np.asarray(json.loads(record.read_text())['frames'][0]['camera_matrix'])
    B,eye=cam[:3,:3],cam[:3,3];scale=768/(3.82*1.15)
    H=np.asarray(head.matrix_world);inv=np.linalg.inv(H)
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    ray=Vector(inv[:3,:3]@(-B[:,2])).normalized()
    def local(x,y,z):
        w=eye+((x-384)[:,None]*B[:,0]+(384-y)[:,None]*B[:,1]+z[:,None]*B[:,2])/scale
        return w@inv[:3,:3].T+inv[:3,3]
    x,y=np.meshgrid(X,Y);x=x.ravel();y=y.ravel();start=local(x,y,np.zeros(len(y)))
    zskin=np.zeros(len(y))
    for i,p in enumerate(start):
        hit=skin.ray_cast(Vector(p),ray,28)[0]
        if hit is None:
            if alpha.ravel()[i]>.02:raise ValueError('Required native lip surface unavailable')
            continue
        zskin[i]=(H[:3,:3]@np.asarray(hit)+H[:3,3]-eye)@B[:,2]*scale
    zskin=zskin.reshape(nr,nc)
    # Respect the actual beard's depth where the outer curls join the cheeks.
    back=np.full((nr,nc),-np.inf)
    for ob in bpy.context.scene.objects:
        if ob.hide_render or not ob.name.startswith('Beard |') or ob.type not in ('CURVE','MESH'):continue
        pts,_=geometry.surface(ob);m=np.asarray(ob.matrix_world)
        q=(pts[::2,:3]@m[:3,:3].T+m[:3,3]-eye)@B*scale
        col=np.rint(384+q[:,0]-X[0]).astype(int);row=np.rint(384-q[:,1]-Y[0]).astype(int)
        ok=(col>=0)&(col<nc)&(row>=0)&(row<nr)
        np.maximum.at(back,(row[ok],col[ok]),q[ok,2])
    back=np.where(np.isfinite(back),np.minimum(back,zskin+29),zskin)
    for _ in range(5):
        pad=np.pad(back,1,mode='edge')
        back=(3*back+pad[1:-1,:-2]+pad[1:-1,2:]+pad[:-2,1:-1]+pad[2:,1:-1])/7
    frac=np.clip((Y[:,None]+3-data['top'])/np.maximum(3,data['bottom']-data['top']),0,1)
    bulge=np.sin(frac*np.pi)**.8
    center=np.abs(X-382);corner=np.clip((center-33)/36,0,1)
    surface=zskin+.60+4.2*bulge+corner[None,:]*np.maximum(0,back-zskin)
    coords=local(x,y,surface.ravel())
    # Only build polygons carrying actual hair. This prevents an invisible
    # sheet over the mouth from supplying either a visible surface or shadow.
    keep=(np.maximum.reduce([alpha[:-1,:-1],alpha[:-1,1:],alpha[1:,:-1],alpha[1:,1:]])>.06)
    row,col=np.nonzero(keep);k=row*nc+col
    faces=np.column_stack((k+nc,k+nc+1,k+1,k))
    me=bpy.data.meshes.new('Moustache | contoured wing support');me.from_pydata(coords.tolist(),[],faces.tolist());me.update()
    obj=bpy.data.objects.new('Moustache | traced wings on fitted lip',me)
    bpy.context.scene.collection.objects.link(obj);obj.parent=head
    for f in me.polygons:f.use_smooth=True
    colors=me.color_attributes.new('Wing pigment','FLOAT_COLOR','POINT')
    bed_alpha=alpha
    if feather:
        bed_alpha=alpha*(.10+.33*np.sin(frac*np.pi)**1.3)
    cc=np.stack((pigment,pigment*.78,pigment*.65,bed_alpha),axis=-1)
    colors.data.foreach_set('color',cc.astype('f').ravel())
    mat=bpy.data.materials.new('Moustache | traced root bed');mat.use_nodes=True
    tree=mat.node_tree;shade=tree.nodes['Principled BSDF'];v=tree.nodes.new('ShaderNodeVertexColor');v.layer_name=colors.name
    tree.links.new(v.outputs['Color'],shade.inputs['Base Color']);tree.links.new(v.outputs['Alpha'],shade.inputs['Alpha'])
    shade.inputs['Roughness'].default_value=.83;shade.inputs['Specular IOR Level'].default_value=.15;me.materials.append(mat)
    for old in ['Moustache | rooted swept wings','Moustache | upper lip and cheek curls']:
        if bpy.data.objects.get(old):bpy.data.objects[old].hide_render=True;bpy.data.objects[old].hide_viewport=True
    def at(grid,u,v):
        u=np.clip(u,0,nc-1.01);v=np.clip(v,0,nr-1.01);i=u.astype(int);j=v.astype(int);f=u-i;g=v-j
        return (1-f)*((1-g)*grid[j,i]+g*grid[j+1,i])+f*((1-g)*grid[j,i+1]+g*grid[j+1,i+1])
    rng=np.random.default_rng(562192);curves=bpy.data.curves.new('Upper lip | naturally divided fibres','CURVE')
    curves.dimensions='3D';curves.bevel_depth=.0021;curves.bevel_resolution=0
    hair=bpy.data.objects.new('Moustache | directed outer and central strands',curves);bpy.context.scene.collection.objects.link(hair);hair.parent=head
    levels=[.007,.014,.024,.040,.063,.091,.128]
    for val in levels:
        m=bpy.data.materials.new('Moustache | warm black');m.use_nodes=True;bs=m.node_tree.nodes['Principled BSDF']
        bs.inputs['Base Color'].default_value=(val,val*.79,val*.66,1);bs.inputs['Roughness'].default_value=.72;bs.inputs['Specular IOR Level'].default_value=.20;curves.materials.append(m)
    n=17600 if feather else 4600
    u=rng.uniform(1,nc-2,n);v=rng.uniform(1,nr-2,n);ok=rng.random(n)<at(alpha,u,v);u=u[ok];v=v[ok];n=len(u)
    direction=np.sign(X[0]+u-382);speed=rng.uniform(.55,1.65,n);prior=np.stack((direction*.60,np.full(n,.8)))
    steps=[];alive=np.ones(n,bool);counts=np.zeros(n,int)
    for _ in range(28):
        dx=at(flow[0],u,v);dy=at(flow[1],u,v);sign=np.where(dx*prior[0]+dy*prior[1]<0,-1.,1.)
        dx=.78*dx*sign+.22*direction;dy=.78*dy*sign+.13;mag=np.maximum(.01,np.hypot(dx,dy));prior=np.stack((dx/mag,dy/mag))
        alive&=(at(alpha,u,v)>.2)&(u>1)&(u<nc-2)&(v>1)&(v<nr-2)
        steps.append(np.stack((u,v),axis=1));counts+=alive
        u=u+speed*prior[0];v=v+speed*prior[1]
    traces=np.stack(steps,axis=1)
    for trace,length in zip(traces,counts):
        if length<5:continue
        u,v=trace[:length].T;t=np.linspace(0,1,length)
        z=at(surface,u,v)+.18+np.sin(t*np.pi)*rng.uniform(.5,2.8)
        if feather:z+=np.sin(t*np.pi)*rng.uniform(.1,1.3)+rng.uniform(-.25,.25)
        co=local(u+X[0],v+Y[0],z);sp=curves.splines.new('POLY');sp.points.add(length-1)
        sp.points.foreach_set('co',np.column_stack((co,np.ones(length))).astype('f').ravel())
        sp.points.foreach_set('radius',(rng.uniform(.48,1.)*(.38+.62*np.sin(np.pi*(.08+.85*t)))*(1-t**2)).astype('f'))
        val=float(np.median(at(pigment,u,v)))*rng.uniform(.7,1.6)
        if feather:val*=rng.uniform(.65,2.4)
        sp.material_index=int(np.argmin(abs(np.array(levels)-val)))
    return dict(reference_wings562=True,native_wing_fibres=len(curves.splines))
