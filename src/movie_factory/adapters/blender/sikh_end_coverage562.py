"""Give every old jaw layer the same measured optical boundary; preserve native scalp roots."""
import json
import numpy as np

def apply(bpy,head,root,h):
    group=bpy.data.node_groups.new('Jaw | transparent spaces between genuine ends','ShaderNodeTree')
    group.interface.new_socket(name='Coverage',in_out='OUTPUT',socket_type='NodeSocketFloat')
    nodes=group.nodes;link=group.links.new;end=nodes.new('NodeGroupOutput')
    def plug(v,s):
        if isinstance(v,(int,float,tuple)):s.default_value=v
        else:link(v,s)
    def calc(op,a,b):
        n=nodes.new('ShaderNodeMath');n.operation=op;plug(a,n.inputs[0]);plug(b,n.inputs[1]);return n.outputs[0]
    def vector(x,y,z):
        n=nodes.new('ShaderNodeCombineXYZ')
        for k,v in enumerate([x,y,z]):plug(v,n.inputs[k])
        return n.outputs[0]
    def dot(a,b):
        n=nodes.new('ShaderNodeVectorMath');n.operation='DOT_PRODUCT';plug(a,n.inputs[0]);plug(tuple(b),n.inputs[1]);return n.outputs['Value']
    tex=nodes.new('ShaderNodeTexCoord');tex.object=head;pos=tex.outputs['Object']
    sp=nodes.new('ShaderNodeSeparateXYZ');link(pos,sp.inputs[0]);x,y,z=sp.outputs
    mirror=vector(calc('ABSOLUTE',x,0),y,z)
    H=np.asarray(head.matrix_world);S=768/(3.82*1.15);cover=[]
    for i,(p,kind,digest) in enumerate([('front','front','9e6b588b22c0c2934fbad7c4e9cb42e51904314b8cbfba25cbb1e331705b3043'),('profile','side','6eb894acd4d4f11d27af2bb95bf69cc2eee9a6d63e456d425449f4142346cddb')]):
        src=root/f'results/sikh562-groom/tips-{kind}.png';h.checked(src,digest)
        im=bpy.data.images.load(str(src),check_existing=False);im.colorspace_settings.name='Non-Color';im.pack()
        a=np.array(json.loads((root/f'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-{p}/frames.json').read_text())['frames'][0]['camera_matrix']);P=H[:3,3]-a[:3,3];w,hh=im.size
        u=calc('ADD',dot(pos if not i else mirror,H[:3,:3].T@a[:3,0]*S/w),float(((239 if i else 384)+P@a[:3,0]*S)/w))
        v=calc('ADD',dot(pos if not i else mirror,H[:3,:3].T@a[:3,1]*S/hh),float(1-((325 if i else 384)-P@a[:3,1]*S)/hh))
        sample=nodes.new('ShaderNodeTexImage');sample.image=im;sample.extension='EXTEND';link(vector(u,v,0),sample.inputs['Vector'])
        ch=nodes.new('ShaderNodeSeparateColor');link(sample.outputs['Color'],ch.inputs[0])
        cover.append(calc('SUBTRACT',1,calc('MULTIPLY',ch.outputs[1],calc('SUBTRACT',1,calc('POWER',ch.outputs[0],2.2)))))
    link(calc('MINIMUM',cover[0],cover[1]),end.inputs[0]);done={}
    for obj in bpy.context.scene.objects:
        if obj.hide_render or obj.type not in ('CURVE','MESH') or not obj.name.startswith('Beard |'):continue
        if obj.name.startswith('Beard | free group volumes'):continue
        if obj.name=='Beard | hanging terminal curls':
            obj.data.bevel_depth*=.54
            for j,sp in enumerate(obj.data.splines):
                if (j*7919)%101<49:
                    sp.points.foreach_set('radius',np.zeros(len(sp.points),'f'))
        for i,old in enumerate(list(obj.data.materials)):
            if not old or not old.use_nodes:continue
            if old.name in done:obj.data.materials[i]=done[old.name];continue
            m=old.copy();done[old.name]=m;obj.data.materials[i]=m;nt=m.node_tree
            node=nt.nodes.new('ShaderNodeGroup');node.node_tree=group
            for bs in list(nt.nodes):
                if bs.type!='BSDF_PRINCIPLED':continue
                alpha=bs.inputs['Alpha'];times=nt.nodes.new('ShaderNodeMath');times.operation='MULTIPLY'
                if alpha.links:nt.links.new(alpha.links[0].from_socket,times.inputs[0])
                else:times.inputs[0].default_value=alpha.default_value
                nt.links.new(node.outputs['Coverage'],times.inputs[1]);nt.links.new(times.outputs[0],alpha)
    return dict(registered_edge_material_count=len(done))
