"""Allow light through overlapping distal hair and preserve the exposed lip and cheek."""
import json
import numpy as np

def apply(bpy,head,root):
    group=bpy.data.node_groups.new('Jaw | distal optical depth','ShaderNodeTree')
    group.interface.new_socket(name='Lower coat',in_out='OUTPUT',socket_type='NodeSocketFloat')
    end=group.nodes.new('NodeGroupOutput');src=group.nodes.new('ShaderNodeTexCoord');src.object=head
    H=np.array(head.matrix_world);scale=768/(3.82*1.15)
    r=root/'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-front/frames.json'
    C=np.array(json.loads(r.read_text())['frames'][0]['camera_matrix'])
    dot=group.nodes.new('ShaderNodeVectorMath');dot.operation='DOT_PRODUCT';dot.inputs[1].default_value=tuple(-H[:3,:3].T@C[:3,1]*scale)
    group.links.new(src.outputs['Object'],dot.inputs[0]);add=group.nodes.new('ShaderNodeMath');add.operation='ADD'
    add.inputs[1].default_value=float(384-(H[:3,3]-C[:3,3])@C[:3,1]*scale)
    group.links.new(dot.outputs['Value'],add.inputs[0])
    ramp=group.nodes.new('ShaderNodeMapRange');ramp.interpolation_type='SMOOTHERSTEP';ramp.clamp=True
    ramp.inputs['From Min'].default_value=580;ramp.inputs['From Max'].default_value=635
    group.links.new(add.outputs[0],ramp.inputs['Value']);group.links.new(ramp.outputs[0],end.inputs[0])
    done={};count=0
    for ob in bpy.context.scene.objects:
        if ob.hide_render or not ob.name.startswith('Beard |') or ob.type not in ('CURVE','MESH'):continue
        if ob.name=='Beard | hanging terminal curls':
            ob.data.bevel_depth*=.60
            for j,sp in enumerate(ob.data.splines):
                if (j*7919)%101<52:sp.points.foreach_set('radius',np.zeros(len(sp.points),'f'))
        for slot,old in enumerate(list(ob.data.materials)):
            if not old or not old.use_nodes:continue
            if old.name in done:ob.data.materials[slot]=done[old.name];continue
            m=old.copy();done[old.name]=m;ob.data.materials[slot]=m;nt=m.node_tree
            gn=nt.nodes.new('ShaderNodeGroup');gn.node_tree=group;fac=gn.outputs[0]
            pigment=nt.nodes.new('ShaderNodeGroup');pigment.node_tree=bpy.data.node_groups['Hair locks | rest-space source variation']
            lp=nt.nodes.new('ShaderNodeLightPath')
            def calc(op,a,b):
                n=nt.nodes.new('ShaderNodeMath');n.operation=op
                for val,s in zip((a,b),n.inputs):
                    if isinstance(val,(float,int)):s.default_value=val
                    else:nt.links.new(val,s)
                return n.outputs[0]
            shadow=calc('SUBTRACT',1,calc('MULTIPLY',.84,calc('MULTIPLY',fac,lp.outputs['Is Shadow Ray'])))
            for bs in list(nt.nodes):
                if bs.type!='BSDF_PRINCIPLED':continue
                alpha=bs.inputs['Alpha'];prev=alpha.links[0].from_socket if alpha.links else alpha.default_value
                nt.links.new(calc('MULTIPLY',prev,shadow),alpha)
                mix=nt.nodes.new('ShaderNodeMixRGB')
                nt.links.new(calc('MULTIPLY',fac,.57),mix.inputs[0])
                base=bs.inputs['Base Color']
                if base.links:nt.links.new(base.links[0].from_socket,mix.inputs[1])
                else:mix.inputs[1].default_value=base.default_value[:]
                nt.links.new(pigment.outputs['Pigment'],mix.inputs[2]);nt.links.new(mix.outputs[0],base)
                sheen=bs.inputs['Sheen Weight'];oldval=sheen.links[0].from_socket if sheen.links else sheen.default_value
                nt.links.new(calc('ADD',oldval,calc('MULTIPLY',fac,.26)),sheen)
                count+=1
    return dict(distal_optical_depth562=count)
