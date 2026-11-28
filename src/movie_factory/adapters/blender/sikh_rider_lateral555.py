"""Fit the two lateral falls to the registered profile of the actual actor."""
import json
import numpy as np


def register(bpy,head,root,geometry,h):
    guide=root/'.runtime/factory-native/sikh552-rider-face-turban-c103-alarpigment-profile/frames.json'
    h.checked(guide,'f5d7b8ec6c5e68ebd8b65bb744afebc788f55e43fa086445cffa0a4f10dc3c92')
    m=np.array(json.loads(guide.read_text())['frames'][0]['camera_matrix'])
    scale=768/(3.82*1.15)
    rows=[412,426,438,452,470,487,505,521,538,552,566,578,590,603,614,630]
    fore=[68,65,63,65,69,69,64,49,41,39,40,44,51,63,85,100]
    rear=[245,246,245,244,243,242,242,242,242,240,235,216,180,158,137,126]
    # Keep the edge behind the nose tip; copy the almost continuous cheek-to-
    # hem sweep, and carry the real lock directions around the curved surface.
    wanted_fore=[68,65,58,53,48,46,43,41,40,41,42,45,51,63,87,102]
    wanted_rear=[245,246,244,241,239,234,228,224,220,216,210,199,178,153,134,126]
    def coordinates(points):
        mirror=points.copy();mirror[:,0]=np.abs(mirror[:,0])
        world=np.array(head.matrix_world)
        v=mirror@world[:3,:3].T+world[:3,3]
        camera=(v-m[:3,3])@m[:3,:3]
        return 239+scale*camera[:,0],325-scale*camera[:,1]
    counters=[]
    for ob in bpy.context.scene.objects:
        if not ob.name.startswith('Beard |') or ob.hide_render or ob.type not in ('MESH','CURVE'):continue
        pts,counts=geometry.surface(ob)
        tf=np.array(head.matrix_world.inverted_safe()@ob.matrix_world);inv=np.linalg.inv(tf)
        before=pts[:,:3]@tf[:3,:3].T+tf[:3,3];after=before.copy()
        x,y=coordinates(before)
        f,r=[np.interp(y,rows,v) for v in (fore,rear)]
        w=np.clip((x-f)/(r-f),0,1)
        delta=(1-w)*(np.interp(y,rows,wanted_fore)-f)+w*(np.interp(y,rows,wanted_rear)-r)
        envelope=np.clip((y-423)/45,0,1)*np.clip((629-y)/35,0,1)
        angle=np.arctan2(before[:,0],-before[:,1]-.58)
        curl=envelope*np.sin(8.4*angle+8*before[:,2]+.8*np.sin(3.2*angle+before[:,2]))
        after[:,1]+=delta/scale+.008*curl*np.cos(angle)
        after[:,0]+=.014*curl*np.sin(angle)
        edited=np.any(after!=before,axis=1)
        pts[edited,:3]=after[edited]@inv[:3,:3].T+inv[:3,3]
        geometry.assign(ob,pts,counts)
        counters.append((ob.name,int(edited.sum())))
        if ob.name=='Beard | registered rooted waves':
            atlas=root/'results/sikh555-rider/profile-lock-colour.png'
            h.checked(atlas,'39b090dd69d703608de12d59afe2aae8715daaa989ab23de5d51110faf02e0f8')
            mesh=ob.data;prior=mesh.uv_layers.active.name
            idcs=np.array([l.vertex_index for l in mesh.loops])
            x,y=coordinates(after)
            uv=mesh.uv_layers.new(name='Lateral growth from the portrait study')
            uv.data.foreach_set('uv',np.stack((x/488,1-y/654),axis=1)[idcs].astype('f').ravel())
            mesh.uv_layers.active=mesh.uv_layers[prior]
            weight=mesh.attributes.new('Lateral colour blend','FLOAT','POINT')
            mesh.update()
            normals=np.array([v.normal[:] for v in mesh.vertices])
            # A side photograph compresses to a streak when projected at a
            # grazing angle across forward-facing locks. Fade before grazing.
            side=np.clip((np.abs(normals[:,0])-.56)/.36,0,1)
            v=np.clip((np.abs(after[:,0])-.32)/.47,0,1)
            weight.data.foreach_set('value',(.67*v*v*(3-2*v)*side*side*(3-2*side)).astype('f'))
            tree=mesh.materials[0].node_tree;sh=tree.nodes['Principled BSDF']
            src=sh.inputs['Base Color'].links[0].from_socket
            coords=tree.nodes.new('ShaderNodeUVMap');coords.uv_map=uv.name
            tex=tree.nodes.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(atlas));tex.image.pack();tex.extension='CLIP'
            tree.links.new(coords.outputs[0],tex.inputs[0])
            attr=tree.nodes.new('ShaderNodeAttribute');attr.attribute_name=weight.name
            product=tree.nodes.new('ShaderNodeMath');product.operation='MULTIPLY'
            tree.links.new(tex.outputs['Alpha'],product.inputs[0]);tree.links.new(attr.outputs['Fac'],product.inputs[1])
            mix=tree.nodes.new('ShaderNodeMixRGB');tree.links.new(product.outputs[0],mix.inputs[0])
            tree.links.new(src,mix.inputs[1]);tree.links.new(tex.outputs['Color'],mix.inputs[2])
            tree.links.new(mix.outputs[0],sh.inputs['Base Color']);tree.links.new(mix.outputs[0],sh.inputs['Emission Color'])
    if not counters or not any(v for _,v in counters):raise ValueError('No lateral beard registered')
    return dict(lateral_groom_layers=counters,registered_profile=True)
