"""Replace existing support *and* hair within one cheek lock footprint."""
import numpy as np

def part_existing(bpy,obj,weight,indices,counts):
    if obj.type=='CURVE':
        mask=np.ones(int(counts.sum()),dtype='f')
        mask[indices]=1-weight
        offset=0
        for sp,n in zip(obj.data.splines,counts):
            f=mask[offset:offset+n];offset+=n
            if f.min()>.999:continue
            r=np.empty(n,'f');sp.points.foreach_get('radius',r)
            sp.points.foreach_set('radius',r*f)
        return
    mesh=obj.data
    alpha=np.zeros(len(mesh.vertices),'f');alpha[indices]=weight
    attr=mesh.attributes.new('jaw_inset561','FLOAT','POINT')
    attr.data.foreach_set('value',alpha)
    for i,old in enumerate(list(mesh.materials)):
        if not old or not old.use_nodes:continue
        mat=old.copy();mesh.materials[i]=mat
        graph=mat.node_tree
        out=next(n for n in graph.nodes if n.type=='OUTPUT_MATERIAL' and n.is_active_output)
        link=out.inputs['Surface'].links
        if not link:continue
        surface=link[0].from_socket
        fac=graph.nodes.new('ShaderNodeAttribute');fac.attribute_name=attr.name
        mix=graph.nodes.new('ShaderNodeMixShader');clear=graph.nodes.new('ShaderNodeBsdfTransparent')
        graph.links.new(fac.outputs['Fac'],mix.inputs[0]);graph.links.new(surface,mix.inputs[1])
        graph.links.new(clear.outputs[0],mix.inputs[2]);graph.links.new(mix.outputs[0],out.inputs['Surface'])
