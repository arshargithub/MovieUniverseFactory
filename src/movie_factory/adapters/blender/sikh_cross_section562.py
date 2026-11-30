"""Fit the hanging hair to common frontal and side silhouettes and feather its optical edge."""
import json
import numpy as np

def ease(x):
    x=np.clip(x,0,1);return x*x*(3-2*x)

def fit(bpy,head,root,h,geo):
    coat=bpy.data.objects['Beard | outer draped groups'];me=coat.data
    H=np.asarray(head.matrix_world);scale=768/(3.82*1.15)
    cameras=[]
    for view in ['front','profile']:
        rec=root/f'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-{view}/frames.json'
        cameras.append(np.asarray(json.loads(rec.read_text())['frames'][0]['camera_matrix']))
    F,S=cameras
    matrix=np.array([F[:3,0],S[:3,0],F[:3,1]])
    origins=np.array([F[:3,3]@matrix[0],S[:3,3]@matrix[1],F[:3,3]@matrix[2]])
    def xyz(x,s,y):
        p=np.stack([x-384,s-239,384-y],axis=-1)/scale+origins
        return p@np.linalg.inv(matrix).T
    def project(w):
        q=(w-F[:3,3])@F[:3,:3]*scale;r=(w-S[:3,3])@S[:3,:3]*scale
        return 384+q[...,0],239+r[...,0],384-q[...,1]
    rows=[390,425,454,475,500,524,550,575,598,618,639,654,666,676,684,689,693,699]
    L=[252,243,235,231,231,232,235,243,251,265,281,298,313,330,349,364,378,382]
    R=[505,504,506,508,508,509,508,507,503,498,488,473,455,435,407,391,384,382.3]
    P=[93,80,69,63,49,41,39,40,42,43,48,54,62,72,83,94,103,110]
    Q=[237,240,241,242,240,237,227,215,194,176,153,138,121,111,103,100,106,111]
    def bounds(y):
        return [np.interp(y,rows,u) for u in (L,R,P,Q)]
    def coverage(x,s,y,a):
        d=abs(x-382);top=np.interp(d,[0,22,46,64,86,125,155],[492,500,501,467,429,421,430])
        sidey=y-59
        up=np.interp(s,[24,66,99,126,151,178,200,225,250],[439,421,401,374,345,316,295,315,373])
        return ease((y-top)/22)*ease((sidey-up-12)/25)*ease((2.8-abs(a))/.42)*ease((697-y)/9)
    nr,na=137,192
    a,y=np.meshgrid(np.linspace(-np.pi,np.pi,na,endpoint=False),np.linspace(698,389,nr))
    l,r,p,q=bounds(y);rx=(r-l)/2;rs=(q-p)/2
    x=(r+l)/2+rx*np.sin(a);s=(q+p)/2-rs*np.cos(a)
    active=coverage(x,s,y,a)
    # Curl the free length in depth along individually staggered vertical
    # groups. Root/hem fade prevents a new contour lip on the mesh.
    fall=ease((y-464)/68)*ease((692-y)/17)
    theta=a+.038*np.sin(8*a+.053*y)+.048*np.sin(3*a-.044*y)
    edge=1+fall*(.013*np.sin(13*theta-.021*y)+.014*np.sin(23*theta+.015*y))
    w=xyz((r+l)/2+rx*np.sin(a)*edge,(q+p)/2-rs*np.cos(a)*edge,y)
    native=(w-H[:3,3])@np.linalg.inv(H[:3,:3]).T
    me.vertices.foreach_set('co',native.astype('f').ravel());me.update()
    ids=np.array([v.vertex_index for v in me.loops])
    branches=[];pics=[]
    for i,(uvname,name,digest) in enumerate([('Frontal hair','front','07ac2291d83c12ad576ce76f1c00bbd4cf153e83f200da21895865eb48f58fe5'),('Side hair','side','6c028069f142af9b5af83513c060f97838bb82b06b4330542405578caa1fd971')]):
        path=root/f'results/sikh562-groom/locks-matte-{name}.png';h.checked(path,digest)
        im=bpy.data.images.load(str(path),check_existing=False);im.pack();pics.append(im)
        ww,hh=im.size
        xy=np.stack([s if i else x,(y-59 if i else y)],axis=-1)
        uv=np.stack([xy[...,0]/ww,1-xy[...,1]/hh],axis=-1).reshape(-1,2)[ids]
        me.uv_layers[uvname].data.foreach_set('uv',uv.astype('f').ravel())
    me.attributes['Coat coverage'].data.foreach_set('value',active.astype('f').ravel())
    sidew=ease((abs(a)-.66)/.64)
    me.attributes['Side contribution'].data.foreach_set('value',sidew.astype('f').ravel())
    nt=me.materials[0].node_tree
    textures=sorted([n for n in nt.nodes if n.type=='TEX_IMAGE'],key=lambda n:'side' in n.image.name)
    for node,img in zip(textures,pics):node.image=img
    al=nt.nodes.new('ShaderNodeMixRGB')
    att=next(n for n in nt.nodes if n.type=='ATTRIBUTE' and n.attribute_name=='Side contribution')
    nt.links.new(att.outputs['Fac'],al.inputs[0])
    for i,tex in enumerate(textures):nt.links.new(tex.outputs['Alpha'],al.inputs[i+1])
    bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
    bs.inputs['Emission Strength'].default_value=.045
    mul=nt.nodes.new('ShaderNodeMath');mul.operation='MULTIPLY'
    nt.links.new(bs.inputs['Alpha'].links[0].from_socket,mul.inputs[0]);nt.links.new(al.outputs[0],mul.inputs[1]);nt.links.new(mul.outputs[0],bs.inputs['Alpha'])
    # Re-seat only the inherited layers outside the new sections. This avoids
    # broad transverse shelves showing *through* the new descending growth.
    affected=0
    for ob in bpy.context.scene.objects:
        if ob==coat or ob.hide_render or not ob.name.startswith('Beard |') or ob.type not in ('CURVE','MESH'):continue
        pts,counts=geo.surface(ob);T=np.asarray(ob.matrix_world);world=pts[:,:3]@T[:3,:3].T+T[:3,3]
        u,v,yy=project(world);left,right,fore,aft=bounds(yy)
        radx=np.maximum(3,(right-left)/2);rads=np.maximum(4,(aft-fore)/2)
        mid=(right+left)/2;mid2=(aft+fore)/2
        xx=(u-mid)/radx;ss=(v-mid2)/rads
        phase=np.arctan2(xx,-ss);rho=np.hypot(xx,ss);weight=coverage(u,v,yy,phase)*ease((686-yy)/24)
        target=.955 if counts is None else .983
        k=np.minimum(1,target/np.maximum(.01,rho))
        mix=weight*(1-k)
        dx=(mid-u)*mix;ds=(mid2-v)*mix
        shift=np.stack([dx,ds,np.zeros_like(dx)],axis=-1)@np.linalg.inv(matrix).T/scale
        pts[:,:3]+=shift@np.linalg.inv(T[:3,:3]).T;geo.assign(ob,pts,counts);affected+=int(np.count_nonzero(abs(dx)+abs(ds)>.8))
    return dict(registered_sections562=True,reseated_points=affected)
