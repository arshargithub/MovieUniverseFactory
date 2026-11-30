"""Bind the reference hair variation to native head space across the visible groom."""
import json
import numpy as np

def apply(bpy,head,root,h):
    grp=bpy.data.node_groups.new('Hair locks | rest-space source variation','ShaderNodeTree')
    for key,kind in [('Pigment','NodeSocketColor'),('Mix','NodeSocketFloat'),('Coverage','NodeSocketFloat')]:
        grp.interface.new_socket(name=key,in_out='OUTPUT',socket_type=kind)
    nodes=grp.nodes;link=grp.links.new
    output=nodes.new('NodeGroupOutput')
    def put(arg,inp):
        if isinstance(arg,(tuple,int,float)):inp.default_value=arg
        else:link(arg,inp)
    def math(op,a,b):
        n=nodes.new('ShaderNodeMath');n.operation=op;put(a,n.inputs[0]);put(b,n.inputs[1]);return n.outputs[0]
    def dot(v,w):
        n=nodes.new('ShaderNodeVectorMath');n.operation='DOT_PRODUCT';put(v,n.inputs[0]);put(tuple(w),n.inputs[1]);return n.outputs['Value']
    def combine(x,y,z):
        n=nodes.new('ShaderNodeCombineXYZ')
        for arg,sock in zip([x,y,z],n.inputs):put(arg,sock)
        return n.outputs[0]
    source=nodes.new('ShaderNodeTexCoord');source.object=head;pos=source.outputs['Object']
    split=nodes.new('ShaderNodeSeparateXYZ');link(pos,split.inputs[0]);x,y,z=split.outputs
    ax=math('ABSOLUTE',x,0);mirrored=combine(ax,y,z)
    f=math('DIVIDE',ax,math('MAXIMUM',.01,math('ADD',ax,math('MAXIMUM',.01,math('SUBTRACT',-.67,y)))))
    fac=math('MINIMUM',1,math('MAXIMUM',0,math('MULTIPLY',1.65,math('SUBTRACT',f,.19))))
    H=np.asarray(head.matrix_world);scale=768/(3.82*1.15)
    def channels(view,coord,W,HH,ox,oy,sha):
        cam=np.asarray(json.loads((root/f'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-{view}/frames.json').read_text())['frames'][0]['camera_matrix'])
        A,eye=cam[:3,:3],cam[:3,3];P=H[:3,3]-eye
        u=math('ADD',dot(coord,H[:3,:3].T@A[:,0]*(scale/W)),float((ox+P@A[:,0]*scale)/W))
        v=math('ADD',dot(coord,H[:3,:3].T@A[:,1]*(scale/HH)),float(1-(oy-P@A[:,1]*scale)/HH))
        asset='side' if view=='profile' else 'front';path=root/f'results/sikh562-groom/pigment-{asset}.png';h.checked(path,sha)
        im=bpy.data.images.load(str(path),check_existing=False);im.colorspace_settings.name='Non-Color';im.pack()
        tex=nodes.new('ShaderNodeTexImage');tex.image=im;tex.extension='CLIP';link(combine(u,v,0),tex.inputs['Vector'])
        parts=nodes.new('ShaderNodeSeparateColor');link(tex.outputs['Color'],parts.inputs['Color']);return parts.outputs
    fr=channels('front',pos,768,768,384,384,'43dbb6d245dffcb3f5ea97b90cadf3d6257343bca77cbb420dad33ad96aef71b')
    si=channels('profile',mirrored,488,654,239,325,'14fad6d826d16027af2057d0323949c25cc633b764bba23c6f1bf5982c55480f')
    fw=math('MULTIPLY',fr[1],math('SUBTRACT',1,fac));sw=math('MULTIPLY',si[1],fac)
    total=math('ADD',fw,sw);tone=math('DIVIDE',math('ADD',math('MULTIPLY',fr[0],fw),math('MULTIPLY',si[0],sw)),math('MAXIMUM',.001,total))
    value=math('MULTIPLY',.72,math('POWER',math('ADD',.065,math('MULTIPLY',tone,.68)),2.22))
    link(combine(value,math('MULTIPLY',value,.81),math('MULTIPLY',value,.67)),output.inputs['Pigment'])
    link(math('MULTIPLY',.83,total),output.inputs['Mix'])
    link(math('SUBTRACT',1,math('MULTIPLY',si[2],math('MINIMUM',1,math('MULTIPLY',fac,2.7)))),output.inputs['Coverage'])
    changed={};objects=0
    for ob in bpy.context.scene.objects:
        if ob.hide_render or not ob.name.startswith('Beard |') or ob.type not in ('CURVE','MESH'):continue
        objects+=1
        for slot,old in enumerate(list(ob.data.materials)):
            if not old or not old.use_nodes:continue
            if old.name in changed:ob.data.materials[slot]=changed[old.name];continue
            mat=old.copy();changed[old.name]=mat;ob.data.materials[slot]=mat
            nt=mat.node_tree;g=nt.nodes.new('ShaderNodeGroup');g.node_tree=grp
            for bs in list(nt.nodes):
                if bs.type!='BSDF_PRINCIPLED':continue
                sock=bs.inputs['Base Color'];mix=nt.nodes.new('ShaderNodeMixRGB');mix.blend_type='MIX'
                if sock.links:nt.links.new(sock.links[0].from_socket,mix.inputs[1])
                else:mix.inputs[1].default_value=sock.default_value[:]
                nt.links.new(g.outputs['Pigment'],mix.inputs[2]);nt.links.new(g.outputs['Mix'],mix.inputs[0]);nt.links.new(mix.outputs[0],sock)
                alpha=bs.inputs['Alpha'];times=nt.nodes.new('ShaderNodeMath');times.operation='MULTIPLY'
                if alpha.links:nt.links.new(alpha.links[0].from_socket,times.inputs[0])
                else:times.inputs[0].default_value=alpha.default_value
                nt.links.new(g.outputs['Coverage'],times.inputs[1]);nt.links.new(times.outputs[0],alpha)
    return dict(rest_space_groom562=True,affected_hair_objects=objects,distinct_materials=len(changed))
