"""Identify visible beard components; preserve transparency from their original shaders."""
def mark(bpy):
    from colorsys import hsv_to_rgb
    palette=[(.08,.9,.9),(.96,.19,.025),(.02,.12,.92),(.85,.035,.55),(.06,.68,.06),
             (.91,.64,.025),(.29,.03,.72),(.04,.43,.8),(.45,.66,.018),(.78,.27,.10),
             (.92,.60,.57),(.28,.30,.32),(.12,.34,.20)]
    names={}
    owners=sorted((o for o in bpy.context.scene.objects if o.name.startswith('Beard |') and not o.hide_render and o.type in ('CURVE','MESH')),key=lambda o:o.name)
    for i,obj in enumerate(owners):
        color=palette[i] if i<len(palette) else hsv_to_rgb((i*.618)%1,.8,.66)
        names[obj.name]=color
        # Copies preserve alpha maps, mixed transparency, bump and geometry.
        for slot,old in enumerate(list(obj.data.materials)):
            if not old or not old.use_nodes:continue
            mat=old.copy();obj.data.materials[slot]=mat
            graph=mat.node_tree
            for node in list(graph.nodes):
                if node.type!='BSDF_PRINCIPLED':continue
                dest=[x.to_socket for x in node.outputs[0].links]
                if not dest:continue
                em=graph.nodes.new('ShaderNodeEmission');em.inputs['Color'].default_value=(*color,1)
                alpha=node.inputs['Alpha'];surface=em.outputs[0]
                if alpha.is_linked or alpha.default_value<.9999:
                    mix=graph.nodes.new('ShaderNodeMixShader');clear=graph.nodes.new('ShaderNodeBsdfTransparent')
                    if alpha.is_linked:graph.links.new(alpha.links[0].from_socket,mix.inputs[0])
                    else:mix.inputs[0].default_value=alpha.default_value
                    graph.links.new(clear.outputs[0],mix.inputs[1]);graph.links.new(surface,mix.inputs[2])
                    surface=mix.outputs[0]
                for target in dest:graph.links.new(surface,target)
    return dict(owner561=names,reference_volume=True)
