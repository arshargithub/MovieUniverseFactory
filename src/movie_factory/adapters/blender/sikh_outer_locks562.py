"""Refit the outer hair layer to the registered front and side of the native coat."""
import json
import numpy as np


def ease(x):
    x=np.clip(x,0,1)
    return x*x*(3-2*x)


def apply(bpy,head,root,h,geo,radial):
    H=np.asarray(head.matrix_world);S=768/(3.82*1.15)
    sources=[('front','656cb2ca800fbbbb78039445728ab9abe076ed58378d65c278d41a91fd28715e'),
             ('side','06e4e5672aad9faba05cb359d4d98eee967470d4bd9dd259f9618059f34f5bc3')]
    cams=[];images=[]
    for name,digest in sources:
        path=root/f'results/sikh562-groom/coat-{name}.png';h.checked(path,digest)
        im=bpy.data.images.load(str(path),check_existing=False);im.pack();images.append(im)
        cam='profile' if name=='side' else 'front'
        rec=root/f'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-{cam}/frames.json'
        cams.append(np.array(json.loads(rec.read_text())['frames'][0]['camera_matrix']))
    def coord(v,i):
        v=v.copy()
        if i:v[...,0]=abs(v[...,0])
        w=v@H[:3,:3].T+H[:3,3];mat=cams[i];q=(w-mat[:3,3])@mat[:3,:3]*S
        return np.stack([(239 if i else 384)+q[...,0],(325 if i else 384)-q[...,1]],axis=-1)
    owners=[];samples=[]
    for ob in bpy.context.scene.objects:
        if ob.hide_render or not ob.name.startswith('Beard |') or ob.type not in ('CURVE','MESH'):continue
        pts,counts=geo.surface(ob);transform=np.linalg.solve(H,np.asarray(ob.matrix_world))
        v=pts[:,:3]@transform[:3,:3].T+transform[:3,3];owners.append((ob,pts,counts,transform,v))
        samples.append(v[::max(1,len(v)//180000)])
    nz,na=137,192;zmin,zmax=-2.05,-.23
    def polar(v):
        x,y,z=v.T
        theta=np.arctan2(x,-(y+.51))
        return np.hypot(x,y+.51),(z-zmin)*(nz-1)/(zmax-zmin),(theta+np.pi)*na/(2*np.pi)
    rad,zz,aa=polar(np.vstack(samples));keep=(zz>=0)&(zz<nz-1)
    idx=np.rint(zz[keep]).astype(int)*na+np.rint(aa[keep]).astype(int)%na
    rr=rad[keep];order=np.lexsort((rr,idx));keys,start,count=np.unique(idx[order],return_index=True,return_counts=True)
    radii=np.zeros(nz*na);weights=np.zeros_like(radii)
    radii[keys]=rr[order[start+np.rint(.973*(count-1)).astype(int)]];weights[keys]=np.minimum(1,count/7)
    radii=radii.reshape(nz,na);weights=weights.reshape(nz,na)
    def blur(field):return radial.blur(radial.blur(field,0,3.1),1,2.4)
    density=blur(weights)
    radii=blur(radii*weights)/np.maximum(.001,density)
    a,z=np.meshgrid(np.linspace(-np.pi,np.pi,na,endpoint=False),np.linspace(zmin,zmax,nz))
    v=np.stack((radii*np.sin(a),-.51-radii*np.cos(a),z),axis=-1)
    f,s=[coord(v,i) for i in (0,1)]
    def mask(f,s,a):
        x,y=f[...,0],f[...,1];sx,sy=s[...,0],s[...,1];d=abs(x-382)
        top=np.interp(d,[0,23,47,64,85,140],[489,499,505,470,439,425])
        face=ease((y-top)/23)
        side_top=np.interp(sx,[24,66,99,126,151,178,200,225],[440,421,402,375,344,319,304,330])
        cheek=ease((sy-side_top-22)/31)
        return face*cheek*ease((2.70-abs(a))/.38)*ease((695-y)/20)
    active=mask(f,s,a)*ease((density-.13)/.48)
    side_weight=ease((abs(a)-.58)/.80)
    # Source luminance contributes to true ridges of unequal depth. The
    # return from the front and side changes smoothly around the jaw.
    relief=0.
    for i,(im,xy) in enumerate(zip(images,[f,s])):
        width,height=im.size
        pixels=np.empty(width*height*4,'f');im.pixels.foreach_get(pixels)
        luminance=pixels.reshape(height,width,4)[::-1,:,[0]][:,:,0]
        # Blender gives linear colour here. Work in display-like values for depth.
        lum=np.sqrt(np.maximum(0,luminance))
        hi=radial.blur(radial.blur(lum,0,2),1,2)
        low=radial.blur(radial.blur(lum,0,9),1,9)
        x=np.clip(xy[:,:,0].round().astype(int),0,width-1);y=np.clip(xy[:,:,1].round().astype(int),0,height-1)
        relief+=(side_weight if i else 1-side_weight)*np.clip((hi-low)[y,x]*.46,-.033,.036)
    rr=radii+.004+relief
    v=np.stack((rr*np.sin(a),-.51-rr*np.cos(a),z),axis=-1)
    # Create breathing room for the optically dense middle of each group.
    # Free perimeter, underlip patch and exposed cheek stubble keep their owners.
    for ob,pts,counts,T,old in owners:
        f0,s0=coord(old,0),coord(old,1)
        rad0,_,aa=polar(old);th=aa*(2*np.pi/na)-np.pi
        blend=mask(f0,s0,th)
        push=blend*(.059 if counts is None else .028)
        direction=np.column_stack((np.sin(th),-np.cos(th),np.zeros_like(th)))
        pts[:,:3]-=(direction*push[:,None])@np.linalg.inv(T[:3,:3]).T
        geo.assign(ob,pts,counts)
    faces=[(j*na+i,j*na+(i+1)%na,(j+1)*na+(i+1)%na,(j+1)*na+i) for j in range(nz-1) for i in range(na)]
    mesh=bpy.data.meshes.new('Continuous native outer beard locks');mesh.from_pydata(v.reshape(-1,3).tolist(),[],faces);mesh.update()
    ob=bpy.data.objects.new('Beard | outer draped groups',mesh);bpy.context.scene.collection.objects.link(ob);ob.parent=head
    mesh.polygons.foreach_set('use_smooth',np.ones(len(faces),bool))
    mat=bpy.data.materials.new('Dark hair | registered outer locks');mat.use_nodes=True;mesh.materials.append(mat)
    nt=mat.node_tree;bs=nt.nodes.get('Principled BSDF')
    bs.inputs['Roughness'].default_value=.84;bs.inputs['Specular IOR Level'].default_value=.065
    def attr(name,array):
        p=mesh.attributes.new(name,'FLOAT','POINT');p.data.foreach_set('value',array.astype('f').ravel())
        n=nt.nodes.new('ShaderNodeAttribute');n.attribute_name=name;return n.outputs['Fac']
    ids=np.array([k.vertex_index for k in mesh.loops])
    mix=nt.nodes.new('ShaderNodeMixRGB')
    nt.links.new(attr('Side contribution',side_weight),mix.inputs[0])
    for i,(im,xy) in enumerate(zip(images,[f,s])):
        uv=mesh.uv_layers.new(name=['Frontal hair','Side hair'][i]);w,hh=im.size
        coords=np.stack([xy[:,:,0]/w,1-xy[:,:,1]/hh],axis=-1)
        uv.data.foreach_set('uv',coords.reshape(-1,2)[ids].astype('f').ravel())
        node=nt.nodes.new('ShaderNodeUVMap');node.uv_map=uv.name
        texture=nt.nodes.new('ShaderNodeTexImage');texture.image=im;texture.extension='EXTEND'
        nt.links.new(node.outputs['UV'],texture.inputs['Vector']);nt.links.new(texture.outputs['Color'],mix.inputs[i+1])
    nt.links.new(mix.outputs[0],bs.inputs['Base Color'])
    # A restrained lift within the dark locks retains the painting's separation
    # in the native low-key reveal. The illumination and cast shadows remain live.
    nt.links.new(mix.outputs[0],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=.14
    nt.links.new(attr('Coat coverage',active*.96),bs.inputs['Alpha'])
    bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.18;bump.inputs['Distance'].default_value=.023
    nt.links.new(mix.outputs[0],bump.inputs['Height']);nt.links.new(bump.outputs[0],bs.inputs['Normal'])
    return dict(outer_coat562=True,sampled_bins=len(keys),visible_cells=int(np.count_nonzero(active>.5)))
