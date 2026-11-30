"""Carry portrait hair direction around the turning plane of the jaw in actual head space."""
import json
import numpy as np

def fit(bpy,head,root,h,geo):
    def camera(v):
        return np.asarray(json.loads((root/f'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-{v}/frames.json').read_text())['frames'][0]['camera_matrix'])
    C,F,S=[camera(k) for k in ('left','front','profile')];H=np.asarray(head.matrix_world)
    scale=768/(3.82*1.15)
    D=root/'results/sikh562-groom'
    a=D/'threequarter-pigment.png';h.checked(a,'456d48d7dc61b6148173fb07c1f8bbe4f1bff1b21555a9d7360668c84950788d')
    path=D/'threequarter-directions.npz';h.checked(path,'1e472d111152f5aeb191d87201102a9fe43452db5de9e983f5e0bed4755fb0c3')
    data=np.load(path,allow_pickle=False)
    def ease(x):
        t=np.clip(x,0,1);return t*t*(3-2*t)
    o=bpy.data.objects['Beard | hanging wavy lower growth'];pts,cnt=geo.surface(o);n=int(cnt[0])
    T=np.asarray(o.matrix_world);loc=pts[:,:3]@T[:3,:3].T+T[:3,3]
    v=(loc-H[:3,3])@np.linalg.inv(H[:3,:3]).T
    sign=np.where(v[:,0]>0,-1,1);v[:,0]*=sign
    w=v@H[:3,:3].T+H[:3,3]
    native=(w-C[:3,3])@C[:3,:3]*scale
    x=(384+native[:,0]).reshape(-1,n);y=(384-native[:,1]).reshape(-1,n)
    fx=384+(w-F[:3,3])@F[:3,0]*scale;side=239+(w-S[:3,3])@S[:3,0]*scale
    theta=np.arctan2(abs(fx-382)/130,(126-side)/90)
    sector=(ease((theta-.10)/.48)*ease((2.40-theta)/.79)).reshape(-1,n)
    def at(field,x,y):
        ix=np.clip(x.astype(int),0,766);iy=np.clip(y.astype(int),0,766);u=np.clip(x-ix,0,1);v=np.clip(y-iy,0,1)
        return (1-u)*((1-v)*field[iy,ix]+v*field[iy+1,ix])+u*((1-v)*field[iy,ix+1]+v*field[iy+1,ix+1])
    raw=x.copy();advance=x.copy()
    for k in reversed(range(n-1)):
        dy=y[:,k]-y[:,k+1];u=advance[:,k+1]
        sx=at(data['slope'],u+.5*dy*at(data['slope'],u,y[:,k+1]),.5*(y[:,k]+y[:,k+1]))
        advance[:,k]=u+.80*dy*sx+.20*(raw[:,k]-raw[:,k+1])
    off=np.clip(advance-raw,-18,18)*sector*at(data['coverage'],x,y)*ease(np.linspace(0,1,n)[None,:]/.35)
    local=off.ravel()[:,None]*(np.linalg.solve(H[:3,:3],C[:3,0])/scale);local[:,0]*=sign
    pts[:,:3]+=local@H[:3,:3].T@np.linalg.inv(T[:3,:3]).T;geo.assign(o,pts,cnt)
    g=bpy.data.node_groups['Natural coat | permanent head coordinates'];nodes=g.nodes;L=g.links.new
    end=next(n for n in nodes if n.type=='GROUP_OUTPUT');scale_node=end.inputs[0].links[0].from_node
    old=scale_node.inputs[0].links[0].from_socket
    def put(v,s):
        if isinstance(v,(int,float,tuple)):s.default_value=v
        else:L(v,s)
    def op(k,a,b):
        m=nodes.new('ShaderNodeMath');m.operation=k;put(a,m.inputs[0]);put(b,m.inputs[1]);return m.outputs[0]
    def dot(pos,d):
        m=nodes.new('ShaderNodeVectorMath');m.operation='DOT_PRODUCT';put(pos,m.inputs[0]);put(tuple(H[:3,:3].T@d*scale),m.inputs[1]);return m.outputs['Value']
    def ramp(v,lo,hi):
        m=nodes.new('ShaderNodeMapRange');m.clamp=True;m.interpolation_type='SMOOTHERSTEP';put(v,m.inputs[0]);m.inputs['From Min'].default_value=lo;m.inputs['From Max'].default_value=hi;return m.outputs[0]
    src=nodes.new('ShaderNodeTexCoord');src.object=head
    axes=nodes.new('ShaderNodeSeparateXYZ');L(src.outputs['Object'],axes.inputs[0]);xx,yy,zz=axes.outputs
    combine=nodes.new('ShaderNodeCombineXYZ');put(op('MULTIPLY',-1,op('ABSOLUTE',xx,0)),combine.inputs[0]);put(yy,combine.inputs[1]);put(zz,combine.inputs[2]);pos=combine.outputs[0]
    def projection(cam,axis,centre,factor=1):
        d=cam[:3,axis]*factor
        return op('ADD',dot(pos,d),float(centre+(H[:3,3]-cam[:3,3])@d*scale))
    u=projection(C,0,384);v=projection(C,1,384,-1)
    x=projection(F,0,384);s=projection(S,0,239)
    theta=op('ARCTAN2',op('DIVIDE',op('ABSOLUTE',op('SUBTRACT',x,382),0),130),op('DIVIDE',op('SUBTRACT',126,s),90))
    blend=op('MULTIPLY',ramp(theta,.10,.58),op('SUBTRACT',1,ramp(theta,1.61,2.40)))
    tc=nodes.new('ShaderNodeCombineXYZ');put(op('DIVIDE',u,768),tc.inputs[0]);put(op('SUBTRACT',1,op('DIVIDE',v,768)),tc.inputs[1])
    img=bpy.data.images.load(str(a),check_existing=False);img.pack();tex=nodes.new('ShaderNodeTexImage');tex.image=img;tex.extension='EXTEND';put(tc.outputs[0],tex.inputs[0])
    mix=nodes.new('ShaderNodeMixRGB');put(op('MULTIPLY',.92,op('MULTIPLY',blend,tex.outputs['Alpha'])),mix.inputs[0]);put(old,mix.inputs[1]);put(tex.outputs['Color'],mix.inputs[2]);put(mix.outputs[0],scale_node.inputs[0])
    return {'portrait_growth_real_fibres':len(cnt),'projected_pigment_embedded':True}
