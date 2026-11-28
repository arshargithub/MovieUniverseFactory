"""Remove doubled photographic shadow from the actor's nasal sill on the native skin."""
import json
import numpy as np


def correct(bpy,head,root,h):
    camera=root/'.runtime/factory-native/sikh552-rider-face-turban-c102-shoulderfall-low-frontal-worn/frames.json'
    h.checked(camera,'2a32c909fce1e626e187f06405e4e831d8cfe7a936991e411738d3015da4c0e8')
    m=np.array(json.loads(camera.read_text())['frames'][0]['camera_matrix'])
    mesh=head.data
    pts=np.array([v.co[:] for v in mesh.vertices])
    world=np.array(head.matrix_world)
    xyz=pts@world[:3,:3].T+world[:3,3]
    screen=(xyz-m[:3,3])@m[:3,:3]
    u=384+screen[:,0]*768/(3.82*1.15)
    v=384-screen[:,1]*768/(3.82*1.15)
    coords=np.stack(((u-302)/96,1-(v-348)/55),axis=1)
    coords[pts[:,1]>-.84]=(-2,-2)
    original=mesh.uv_layers.active.name
    uv=mesh.uv_layers.new(name='Nasal sill | original fitting camera')
    indices=np.array([l.vertex_index for l in mesh.loops])
    uv.data.foreach_set('uv',coords[indices].astype('f').ravel())
    mesh.uv_layers.active=mesh.uv_layers[original]
    n=320
    x,y=np.meshgrid(302+96*(np.arange(n)+.5)/n,403-55*(np.arange(n)+.5)/n)
    def ellipse(cx,cy,rx,ry):
        return np.exp(-1.6*(((x-cx)/rx)**2+((y-cy)/ry)**2))
    centre=.79*ellipse(348,376,7.3,11.5)
    rims=.56*ellipse(324,378,6.4,5.8)+.54*ellipse(378,376,5.8,7.4)
    sills=.50*ellipse(331,381.4,10,3.6)+.48*ellipse(366,379.6,11,3.8)
    mask=np.clip(centre+rims+sills,0,.87)
    image=bpy.data.images.new('Nasal sill | local pigment blend',n,n,alpha=True)
    image.colorspace_settings.name='Non-Color'
    pixels=np.ones((n,n,4),'f');pixels[:,:,:3]=mask[:,:,None];image.pixels.foreach_set(pixels.ravel());image.pack()
    tree=mesh.materials[0].node_tree;sh=tree.nodes['Principled BSDF']
    previous=sh.inputs['Base Color'].links[0].from_socket
    mapped=tree.nodes.new('ShaderNodeUVMap');mapped.uv_map=uv.name
    sample=tree.nodes.new('ShaderNodeTexImage');sample.image=image;sample.extension='CLIP'
    tree.links.new(mapped.outputs[0],sample.inputs[0])
    mix=tree.nodes.new('ShaderNodeMixRGB');mix.label='Restore alar rim and columella pigment'
    mix.inputs[2].default_value=(.45,.206,.114,1)
    tree.links.new(sample.outputs['Color'],mix.inputs[0]);tree.links.new(previous,mix.inputs[1]);tree.links.new(mix.outputs[0],sh.inputs['Base Color'])
    return dict(region='Nasal sill and columella pigmentation',camera=str(camera.relative_to(root)),rest_vertices_edited=0)
