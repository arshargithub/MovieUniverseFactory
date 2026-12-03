"""Carry the rider's indigo dye and fine weave in coordinates sewn to the cloth."""
def assign(bpy,donor,rows,cols,root,h):
    import numpy as np
    material=donor.data.materials[0]
    tree=material.node_tree;nodes=tree.nodes;link=tree.links.new
    coarse=17
    uv=[]
    for j in range(rows):
        n=11 if j<coarse else cols
        uv.extend((i/(n-1),1.-j/(rows-1)) for i in range(n))
    if len(donor.data.vertices)==len(uv)+11:uv.extend([(i/10.,1.) for i in range(11)])
    if len(uv)!=len(donor.data.vertices):raise ValueError('SHAMLA_MATERIAL_COORDINATES')
    layer=donor.data.uv_layers.new(name='Cotton grain')
    layer.data.foreach_set('uv',np.array([uv[lp.vertex_index] for lp in donor.data.loops],'f').ravel())
    coord=nodes.new('ShaderNodeUVMap');coord.uv_map=layer.name
    def textile(name,digest,noncolor):
        path=root/'results/sikh555-rider'/name;h.checked(path,digest)
        im=bpy.data.images.load(str(path),check_existing=True)
        if noncolor:im.colorspace_settings.name='Non-Color'
        im.pack();node=nodes.new('ShaderNodeTexImage');node.image=im;return node
    dye=textile('indigo-weft.png','ede6df09c1390f0ccc27bec926d6fcc9d42fcc95819b334f80a39e8272ac4360',False)
    weave=textile('fine-cotton-yarn.png','96f61682ef563db258cf564e8590e259c5ab166b271968b77ea832e19fcf7f9a',True)
    link(coord.outputs[0],dye.inputs[0])
    repeat=nodes.new('ShaderNodeVectorMath');repeat.operation='MULTIPLY'
    repeat.inputs[1].default_value=(15,34,1);link(coord.outputs[0],repeat.inputs[0]);link(repeat.outputs[0],weave.inputs[0])
    shader=nodes.get('Principled BSDF');link(dye.outputs['Color'],shader.inputs['Base Color'])
    shader.inputs['Sheen Weight'].default_value=.24;shader.inputs['Roughness'].default_value=.85
    bump=nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.22;bump.inputs['Distance'].default_value=.0011
    link(weave.outputs['Color'],bump.inputs['Height']);link(bump.outputs[0],shader.inputs['Normal'])
