"""Match the two-view hair albedo over the native lengths in head space with shared optical response."""
import json
import numpy as np

def fit(bpy,head,root,h):
    group=bpy.data.node_groups.new('Natural coat | permanent head coordinates','ShaderNodeTree')
    for name,typ in [('Colour','NodeSocketColor'),('Coverage','NodeSocketFloat')]:group.interface.new_socket(name=name,in_out='OUTPUT',socket_type=typ)
    nodes=group.nodes;link=group.links.new;out=nodes.new('NodeGroupOutput')
    def put(v,s):
        if isinstance(v,(int,float,tuple)):s.default_value=v
        else:link(v,s)
    def op(k,a,b):
        n=nodes.new('ShaderNodeMath');n.operation=k;put(a,n.inputs[0]);put(b,n.inputs[1]);return n.outputs[0]
    def xyz(x,y,z):
        n=nodes.new('ShaderNodeCombineXYZ')
        for v,s in zip((x,y,z),n.inputs):put(v,s)
        return n.outputs[0]
    def ramp(v,start,end):
        n=nodes.new('ShaderNodeMapRange');n.clamp=True;n.interpolation_type='SMOOTHERSTEP';put(v,n.inputs[0])
        n.inputs['From Min'].default_value=start;n.inputs['From Max'].default_value=end
        return n.outputs[0]
    tex=nodes.new('ShaderNodeTexCoord');tex.object=head;pos=tex.outputs['Object'];H=np.asarray(head.matrix_world);scale=768/(3.82*1.15)
    def dot(vec,ori):
        n=nodes.new('ShaderNodeVectorMath');n.operation='DOT_PRODUCT';put(vec,n.inputs[0]);put(tuple(ori),n.inputs[1]);return n.outputs['Value']
    def project(camname,view,digest):
        C=np.asarray(json.loads((root/f'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-{camname}/frames.json').read_text())['frames'][0]['camera_matrix'])
        dx=C[:3,0]*scale;dy=-C[:3,1]*scale;d=H[:3,3]-C[:3,3]
        px=op('ADD',dot(pos,H[:3,:3].T@dx),float((239 if view=='side' else 384)+d@dx))
        py=op('ADD',dot(pos,H[:3,:3].T@dy),float((325 if view=='side' else 384)+d@dy))
        path=root/f'results/sikh562-groom/locks-matte-{view}.png';h.checked(path,digest)
        im=bpy.data.images.load(str(path),check_existing=False);im.pack();w,hh=im.size
        v=op('ADD',py,op('MULTIPLY',4.5,ramp(py,552 if view=='front' else 493,668 if view=='front' else 609)))
        uv=xyz(op('DIVIDE',px,w),op('SUBTRACT',1,op('DIVIDE',v,hh)),0)
        sample=nodes.new('ShaderNodeTexImage');sample.image=im;sample.extension='EXTEND';put(uv,sample.inputs['Vector'])
        return px,py,sample
    x,y,front=project('front','front','07ac2291d83c12ad576ce76f1c00bbd4cf153e83f200da21895865eb48f58fe5')
    s,_,side=project('profile','side','6c028069f142af9b5af83513c060f97838bb82b06b4330542405578caa1fd971')
    lateral=op('ABSOLUTE',op('SUBTRACT',x,382),0)
    fore=op('MAXIMUM',2,op('MULTIPLY',1.22,op('SUBTRACT',122,s)))
    side_weight=ramp(op('DIVIDE',lateral,op('ADD',lateral,fore)),.48,.86)
    f=op('MULTIPLY',op('SUBTRACT',1,side_weight),front.outputs['Alpha']);g=op('MULTIPLY',side_weight,side.outputs['Alpha'])
    den=op('ADD',f,g);mix=nodes.new('ShaderNodeMixRGB')
    put(op('DIVIDE',g,op('MAXIMUM',.001,den)),mix.inputs[0]);put(front.outputs['Color'],mix.inputs[1]);put(side.outputs['Color'],mix.inputs[2])
    safe=nodes.new('ShaderNodeMixRGB');put(ramp(den,.05,.62),safe.inputs[0]);safe.inputs[1].default_value=(.008,.007,.006,1);put(mix.outputs[0],safe.inputs[2])
    scale_node=nodes.new('ShaderNodeVectorMath');scale_node.operation='SCALE';put(safe.outputs[0],scale_node.inputs[0]);scale_node.inputs['Scale'].default_value=2.35
    put(scale_node.outputs[0],out.inputs[0]);put(ramp(y,526,583),out.inputs[1])
    done={}
    for ob in bpy.context.scene.objects:
        if ob.hide_render or ob.type not in ('MESH','CURVE') or not ob.name.startswith('Beard |'):continue
        for slot,old in enumerate(list(ob.data.materials)):
            if not old or not old.use_nodes:continue
            if old.name in done:ob.data.materials[slot]=done[old.name];continue
            m=old.copy();done[old.name]=m;ob.data.materials[slot]=m;nt=m.node_tree
            end=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL' and n.is_active_output)
            oldsurf=end.inputs['Surface'].links[0].from_socket
            oldbs=next((n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'),None)
            if oldbs is None:continue
            gn=nt.nodes.new('ShaderNodeGroup');gn.node_tree=group
            bs=nt.nodes.new('ShaderNodeBsdfPrincipled')
            nt.links.new(gn.outputs[0],bs.inputs['Base Color']);nt.links.new(gn.outputs[0],bs.inputs['Emission Color'])
            bs.inputs['Emission Strength'].default_value=.23;bs.inputs['Roughness'].default_value=.87;bs.inputs['Specular IOR Level'].default_value=.07
            bs.inputs['Sheen Weight'].default_value=.025
            lp=nt.nodes.new('ShaderNodeLightPath');sub=nt.nodes.new('ShaderNodeMath');sub.operation='MULTIPLY_ADD'
            nt.links.new(lp.outputs['Is Shadow Ray'],sub.inputs[0]);sub.inputs[1].default_value=-.84;sub.inputs[2].default_value=1
            alpha=nt.nodes.new('ShaderNodeMath');alpha.operation='MULTIPLY';a=oldbs.inputs['Alpha']
            if a.is_linked:nt.links.new(a.links[0].from_socket,alpha.inputs[0])
            else:alpha.inputs[0].default_value=a.default_value
            nt.links.new(sub.outputs[0],alpha.inputs[1]);nt.links.new(alpha.outputs[0],bs.inputs['Alpha'])
            mixer=nt.nodes.new('ShaderNodeMixShader')
            nt.links.new(gn.outputs[1],mixer.inputs[0]);nt.links.new(oldsurf,mixer.inputs[1]);nt.links.new(bs.outputs[0],mixer.inputs[2]);nt.links.new(mixer.outputs[0],end.inputs['Surface'])
    return {'matched_native_pigment_materials':len(done)}
