"""Carry dark hair pigment to uncovered curls without painting the illuminated collar into them."""
import json
import numpy as np
def fit(bpy,head,root,h):
    g=bpy.data.node_groups['Natural coat | permanent head coordinates']
    for node in list(g.nodes):
        if node.type!='TEX_IMAGE':continue
        side='side' if 'side' in node.image.name else 'front'
        path=root/f'results/sikh562-groom/clean-pigment-{side}.png'
        h.checked(path,{'front':'47acf515f0fa02c38de32619bad297bb332b0889a696d8af227684cfc352349e','side':'8e32f77df0b47c2a4f87d7c22d1b1444ab56ce0d6ec39c0781e51a70acac2774'}[side])
        image=bpy.data.images.load(str(path),check_existing=False);image.pack();node.image=image
    H=np.array(head.matrix_world);scale=768/(3.82*1.15)
    C=np.array(json.loads((root/'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-front/frames.json').read_text())['frames'][0]['camera_matrix'])
    pos=g.nodes.new('ShaderNodeTexCoord');pos.object=head
    dot=g.nodes.new('ShaderNodeVectorMath');dot.operation='DOT_PRODUCT';dot.inputs[1].default_value=tuple(-H[:3,:3].T@C[:3,1]*scale);g.links.new(pos.outputs['Object'],dot.inputs[0])
    y=g.nodes.new('ShaderNodeMath');y.operation='ADD';y.inputs[1].default_value=float(384-(H[:3,3]-C[:3,3])@C[:3,1]*scale);g.links.new(dot.outputs['Value'],y.inputs[0])
    weight=g.nodes.new('ShaderNodeMapRange');weight.interpolation_type='SMOOTHERSTEP';weight.clamp=True;g.links.new(y.outputs[0],weight.inputs[0])
    weight.inputs['From Min'].default_value=632;weight.inputs['From Max'].default_value=677
    weight.inputs['To Min'].default_value=.89;weight.inputs['To Max'].default_value=1.88
    # The previous trial used 2.35 at every depth, washing dense groups grey.
    n=next(n for n in g.nodes if n.type=='VECT_MATH' and n.operation=='SCALE')
    g.links.new(weight.outputs[0],n.inputs['Scale'])
    return {'edge_colour_decontaminated':True,'pigment_scale_dense_end':[.89,1.88]}
