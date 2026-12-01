"""Trusted native entry for the joined rider head, facial groom and cotton panel."""
import importlib.util,json
from pathlib import Path
def sibling(name):
    p=Path(__file__).with_name(name+'.py')
    spec=importlib.util.spec_from_file_location(name,p);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module

def build(out,root,parent,control,h,phase):
    import bpy,numpy as np
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    hair=sibling('sikh_rider_rootgroom')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('RIDER_DRIVER')
    if phase=='tapered_wave_groups' and parent.parent.name=='sikh552-rider-face-turban-c273-seated567-dress':
        return sibling('sikh_rider_twirl567').build(out,root,parent,control,h,sibling('sikh_rider_beard555'))
    head=bpy.data.objects['Sikh rider head'];beard=bpy.data.objects[hair.BASE];crown=bpy.data.objects[hair.CROWN]
    c27=root/'.runtime/factory-native/sikh552-rider-face-turban-c27-cascade-dress/scene.blend'
    if parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c221-lipfan563-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'3faf20addb60ba68f52a0567fbce45ab7ff49ff666d9d6b3efe1a84c84931eae')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        fall=sibling('sikh_moustache_fall563').fit(bpy,head,root,h,outer=True)
        info={'reference_beard':{**prior,**fall}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c220-farcheek563-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'ff7951570663b4c703230615dd14b7e16f137ca3a0e41a3b09d4b93af1075f05')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        fall=sibling('sikh_moustache_fall563').fit(bpy,head,root,h)
        info={'reference_beard':{**prior,**fall}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c219-lowerattached562-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'672e1c916eb849bf179352a26d309a9a99f04c10a78b8c66dae05e9c7f35ee96')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        shape=sibling('sikh_far_cheek563').fit(bpy,root,sibling('sikh_rider_beard555'))
        info={'reference_beard':{**prior,**shape}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c217-lowertraced562-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'04023d2dc3057cfadf59f3b17f587fa14345ac18432949915156c76b3d08003a')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        attachment=sibling('sikh_beard_attach_fibres562').fit(bpy,root,h,sibling('sikh_rider_beard555'))
        info={'reference_beard':{**prior,**attachment}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c216-lowerattachment562-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'a1e27b61e41fb884cadd95b1e30681d96a713ca939ffa3853351e654c7bc9737')
        info={'reference_beard':sibling('sikh_beard_owner561').mark(bpy)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c216-lowerattachment562-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'a1e27b61e41fb884cadd95b1e30681d96a713ca939ffa3853351e654c7bc9737')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        wisp=sibling('sikh_beard_stroke_fibres562').grow(bpy,head,root,h,sibling('sikh_rider_beard555'))
        info={'reference_beard':{**prior,**wisp}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c215-lowerfreelocks562-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'f05c3f92545c7ad3a0deb021415730198b243b30ddc3d91235fb1f55990d4b31')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        back=sibling('sikh_beard_jaw_seam562').fit(bpy,root,sibling('sikh_rider_beard555'))
        info={'reference_beard':{**prior,**back}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c214-lowerobliqueform562-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'bc74ba3df2edba8d9e8a852e1036e4820dd8025125874e1cc83e7154026ccdf6')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        locks=sibling('sikh_beard_free_tips562').fit(bpy,head,root,sibling('sikh_rider_beard555'))
        info={'reference_beard':{**prior,**locks}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c213-lowerportrait562-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'bb8870083084522aed9e942b2c1f61f1d7fa657f5f8e202006000032ac4c2907')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        shape=sibling('sikh_beard_oblique_form562').correct(bpy,head,root,sibling('sikh_rider_beard555'))
        info={'reference_beard':{**prior,**shape}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c212-lowercheeks562-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'14975ec98330b39ba1f5bc62c5f6853d5bc605b3b67c9e01a0797cd5009c2422')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        oblique=sibling('sikh_beard_oblique562').fit(bpy,head,root,h,sibling('sikh_rider_beard555'))
        info={'reference_beard':{**prior,**oblique}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c211-lowerpigmentedge562-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'238761123df44e9b43bcf3a0f339e8dd4efac3069b4a398bc1572cdb7905c358')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        adjust=sibling('sikh_cheek_shoulders562')
        geo=sibling('sikh_rider_beard555')
        shape=adjust.fit(bpy,root,geo)
        tips=adjust.tips(bpy,head,root,h,geo)
        info={'reference_beard':{**prior,**shape,**tips}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c210-lowercoat562-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'58a655c805dfae1f04b11bda870c5839ff0adc46b0ce0be7763698921891a969')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        pigment=sibling('sikh_beard_dark_fibre562').fit(bpy,head,root,h)
        info={'reference_beard':{**prior,**pigment}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c209-lowerseated562-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'6a9912c096de1db61a44018a9a33890b607ea998881cae13ba31ed742bc0c923')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        look=sibling('sikh_beard_body_colour562').fit(bpy,head,root,h)
        info={'reference_beard':{**prior,**look}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c208-lowerfibres562-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'c3c1743dce54fbc955c8be029de485a573cf40365210075f6b692ff83ae2111a')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        flow=sibling('sikh_beard_free_flow562').fit(bpy,head,root,h,sibling('sikh_rider_beard555'))
        info={'reference_beard':{**prior,**flow}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c206-lowerlight562-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'39d1033cc18d9e2bba76d3268bef5e2bb7a185ee7204e419c0212f7652b634cd')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        new=sibling('sikh_beard_hanging562').groom(bpy,head,root,sibling('sikh_rider_beard555'))
        info={'reference_beard':{**prior,**new}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c206-lowerlight562-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'39d1033cc18d9e2bba76d3268bef5e2bb7a185ee7204e419c0212f7652b634cd')
        info={'reference_beard':sibling('sikh_beard_owner561').mark(bpy)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c203-lowerdepth562-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'fe7cb8043cf95402a6f045f80d4d6342fe4784ab6cf857ef82b5fd4996847229')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        surface=sibling('sikh_distal_light562').apply(bpy,head,root)
        info={'reference_beard':{**prior,**surface}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c203-lowerdepth562-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'fe7cb8043cf95402a6f045f80d4d6342fe4784ab6cf857ef82b5fd4996847229')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        coverage=sibling('sikh_end_coverage562').apply(bpy,head,root,h)
        groups=sibling('sikh_locks_volume562').fit(bpy,head,root,h,sibling('sikh_rider_beard555'))
        info={'reference_beard':{**prior,**coverage,**groups}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c203-lowerdepth562-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'fe7cb8043cf95402a6f045f80d4d6342fe4784ab6cf857ef82b5fd4996847229')
        info={'reference_beard':sibling('sikh_beard_owner561').mark(bpy)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c202-lowerterminalfit562-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'90f1539af974cefbe64c96157698ae8e5b63429b79c237395491bb7f776e9a23')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        fit=sibling('sikh_face_growth562').correct(bpy,head,root,sibling('sikh_rider_beard555'))
        info={'reference_beard':{**prior,**fit}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c200-lowersections562-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'c6a96cf09637ccb30ad6bb00fe9066485e01f5d4007fc31f4fdc087626ae89e4')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        geom=sibling('sikh_rider_beard555')
        fit=sibling('sikh_jaw_boundary562').fit(bpy,head,root,h,geom)
        ends=sibling('sikh_terminal_fibres562').apply(bpy,head,root,h,geom)
        info={'reference_beard':{**prior,**fit,**ends}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c199-lowerouter562-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'689bc3b8fac0f98f6431227c037a56b184f4da5bcb7e9362738810f2690d68fd')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        coat=sibling('sikh_cross_section562').fit(bpy,head,root,h,sibling('sikh_rider_beard555'))
        info={'reference_beard':{**prior,**coat}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c198-lowerenvelope562-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'414919314fc174bcb43ac1cffab832c29cfd5d31f429fb40176b4db73670d666')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        coat=sibling('sikh_outer_locks562').apply(bpy,head,root,h,sibling('sikh_rider_beard555'),sibling('sikh_coat_relief562'))
        info={'reference_beard':{**prior,**coat}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c197-lowerrooted562-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'5296ce87af414af761566dff8b24a35c933739cfc17c41a00006d87e0d86b608')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        coat=sibling('sikh_coat_relief562').apply(bpy,head,root,h,sibling('sikh_rider_beard555'))
        lips=sibling('sikh_lip_landmarks562').fit(bpy,head,root,h,sibling('sikh_rider_beard555'),sibling('sikh_jaw_inset561'),strength=.22)
        info={'reference_beard':{**prior,**coat,**lips}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c196-lowerpigment562-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'b996350938e1ccd9ee6697ab06b26c11b97b52802f14b9ceb32e5c9e96f781ee')
        prior=json.loads((parent.parent/'patch-evidence.json').read_text())['reference_beard']
        edges=sibling('sikh_cheek_edge562').fit(bpy,head,root,h,sibling('sikh_rider_beard555'),regrow=True)
        lips=sibling('sikh_lip_landmarks562').fit(bpy,head,root,h,sibling('sikh_rider_beard555'),sibling('sikh_jaw_inset561'),strength=.28)
        wings=sibling('sikh_wing_groups562').grow(bpy,head,root,h)
        hem=sibling('sikh_hem_landmarks562').fit(bpy,root,h,sibling('sikh_rider_beard555'))
        info={'reference_beard':{**prior,**edges,**lips,**wings,**hem}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c193-lowerfeather562-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'77a63f3b0b98b44d6dbc2454b77e425d33159a6945e4839be721c00d3b4155fa')
        visible=[o for o in bpy.context.scene.objects if o.name.startswith('Moustache |') and not o.hide_render]
        if len(visible)!=2:raise ValueError('Expected the two reference-traced moustache layers')
        for ob in visible:ob.hide_render=True;ob.hide_viewport=True
        info={'reference_beard':{'mouth_control562':[o.name for o in visible],'diagnostic_only':True}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c193-lowerfeather562-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'77a63f3b0b98b44d6dbc2454b77e425d33159a6945e4839be721c00d3b4155fa')
        info={'reference_beard':sibling('sikh_lip_landmarks562').fit(bpy,head,root,h,sibling('sikh_rider_beard555'),sibling('sikh_jaw_inset561'))}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c193-lowerfeather562-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'77a63f3b0b98b44d6dbc2454b77e425d33159a6945e4839be721c00d3b4155fa')
        lips=sibling('sikh_lip_landmarks562').fit(bpy,head,root,h,sibling('sikh_rider_beard555'),sibling('sikh_jaw_inset561'),strength=.46)
        coat=sibling('sikh_beard_reflectance562').apply(bpy,head,root,h)
        info={'reference_beard':{**lips,**coat}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c191-lowerfringe562-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'9532a3ddcd5c24221cb3fa09fa2181e341d038c03861546cc86588d955ae6b49')
        geo=sibling('sikh_rider_beard555')
        volume=sibling('sikh_beard_finish562').fit(bpy,root,h,geo)
        wings=sibling('sikh_swept_moustache562').build(bpy,head,root,h,geo)
        info={'reference_beard':{**volume,**wings}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c191-lowerfringe562-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'9532a3ddcd5c24221cb3fa09fa2181e341d038c03861546cc86588d955ae6b49')
        geo=sibling('sikh_rider_beard555')
        volume=sibling('sikh_beard_finish562').fit(bpy,root,h,geo,soft_relief=True)
        wings=sibling('sikh_swept_moustache562').build(bpy,head,root,h,geo,feather=True)
        info={'reference_beard':{**volume,**wings}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c188-mouthseated562-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'60c826aaa98b2080cf8a5e7eb27b7704d9888993de8578cc13d4b02df1a80a61')
        info={'reference_beard':sibling('sikh_lower_groom562').build(bpy,head,root,h,sibling('sikh_rider_beard555'))}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c188-mouthseated562-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'60c826aaa98b2080cf8a5e7eb27b7704d9888993de8578cc13d4b02df1a80a61')
        geo=sibling('sikh_rider_beard555')
        coat=sibling('sikh_lower_groom562').build(bpy,head,root,h,geo,retain_hem=True)
        transition=sibling('sikh_cheek_edge562').fit(bpy,head,root,h,geo)
        lips=sibling('sikh_mouth_window562').fit(bpy,head,root,h,geo,depth_factor=.27,wings_only=True)
        info={'reference_beard':{**coat,**transition,**lips}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c188-mouthseated562-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'60c826aaa98b2080cf8a5e7eb27b7704d9888993de8578cc13d4b02df1a80a61')
        geo=sibling('sikh_rider_beard555')
        coat=sibling('sikh_lower_groom562').build(bpy,head,root,h,geo,retain_hem=True,protect_chin=True)
        transition=sibling('sikh_cheek_edge562').fit(bpy,head,root,h,geo)
        lips=sibling('sikh_mouth_window562').fit(bpy,head,root,h,geo,depth_factor=.40,wings_only=True,sweep=True)
        fringe=sibling('sikh_beard_fringe562').grow(bpy,head,geo)
        info={'reference_beard':{**coat,**transition,**lips,**fringe}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c186-neighboring562-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'cc8bdca3f03725b86c6431cd9e62408380b76c4434b2bb22323d294151992219')
        info={'reference_beard':sibling('sikh_mouth_window562').fit(bpy,head,root,h,sibling('sikh_rider_beard555'))}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c186-neighboring562-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'cc8bdca3f03725b86c6431cd9e62408380b76c4434b2bb22323d294151992219')
        info={'reference_beard':sibling('sikh_mouth_window562').fit(bpy,head,root,h,sibling('sikh_rider_beard555'),depth_factor=.30,opening=.65)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c185-jawrelief561-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'ef7a894c855a85d1260aea6a81860fc2bcff548c412f789d949bd8fe5b276205')
        info={'reference_beard':sibling('sikh_neighbor_groom562').build(bpy,head,root,h,sibling('sikh_rider_beard555'))}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c182-jawflow561-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'3b6ed370fda8ac6b47975b02a7fe3616303850c0b20e7b06eb9e013ecb757337')
        info={'reference_beard':sibling('sikh_lock_relief561').reshape(bpy,root,h,sibling('sikh_rider_beard555'))}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c182-jawflow561-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'3b6ed370fda8ac6b47975b02a7fe3616303850c0b20e7b06eb9e013ecb757337')
        info={'reference_beard':sibling('sikh_beard_owner561').mark(bpy)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-dress/scene.blend').resolve() and phase in ('groom_surface_flow','tapered_wave_groups','continuous_follicles'):
        h.checked(parent,'1c5896fd787f1606e40c58c19844209ea84a644dac9523ac8b566c6625527a31')
        info={'reference_beard':sibling('sikh_jaw_lock561').build(bpy,head,root,h,sibling('sikh_rider_beard555'),study_flow=phase!='groom_surface_flow',inset=sibling('sikh_jaw_inset561') if phase=='continuous_follicles' else None)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c179-slope560-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'04c3cc101f6ee03f582c51d3bc94d2681b356ee3a2cd123236c06bb1007fbf6a')
        info={'reference_beard':sibling('sikh_beard_cheek560').grow_patch(bpy,head,root,h,match_density=True)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c176-chinroots559-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'5de24f1ec830d565b85ec27a57dd669130019fff9ed7abf9631e9408fd5cf372')
        info={'reference_beard':sibling('sikh_beard_cheek560').grow_patch(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c176-chinroots559-dress/scene.blend').resolve() and phase in ('continuous_follicles','tapered_wave_groups'):
        h.checked(parent,'5de24f1ec830d565b85ec27a57dd669130019fff9ed7abf9631e9408fd5cf372')
        info={'reference_beard':sibling('sikh_beard_chin559').follow_chin(bpy,head,root,h,sibling('sikh_rider_beard555'),feather=phase=='tapered_wave_groups')}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c174-outline558-dress/scene.blend').resolve() and phase in ('groom_surface_flow','tapered_wave_groups'):
        h.checked(parent,'150512d72da31a11536b107f5e3b58fd1fd31a0a3995e46020ef40bd53266074')
        info={'reference_beard':sibling('sikh_beard_chin559').shape(bpy,root,h,sibling('sikh_rider_beard555'),preserve_roots=phase=='tapered_wave_groups')}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c165-traced165-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'4021245dfee5e5d69e6db3e8edd0e9e9cdc37e9fd1c4db31af7c8c72b9de3713')
        geometry=sibling('sikh_rider_beard555')
        rebuilt=sibling('sikh_rider_flow556').seat_growth(bpy,head,root,h,geometry)
        bpy.context.view_layer.update()
        info={'reference_beard':sibling('sikh_beard_outline558').narrow(bpy,root,h,geometry),'replayed_c166_roots':rebuilt}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c172-chin557-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'613a95e5f469cb63546dc82c718bedfde1c0758778aa0ce6eabf678ccb00fb98')
        info={'reference_beard':sibling('sikh_rider_chin557').connect(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c165-traced165-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'4021245dfee5e5d69e6db3e8edd0e9e9cdc37e9fd1c4db31af7c8c72b9de3713')
        geometry=sibling('sikh_rider_beard555')
        rebuilt=sibling('sikh_rider_flow556').seat_growth(bpy,head,root,h,geometry)
        bpy.context.view_layer.update()
        info={'reference_beard':sibling('sikh_rider_chin557').build(bpy,head,root,h,geometry),'replayed_c166_roots':rebuilt}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c170-uncut170-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'c1e280ee569c4d833e5e0fbcd4b7ba1a0868c1ce9006b763482a41cc03e2aeb7')
        info={'reference_beard':sibling('sikh_rider_strands556').blend(bpy,head,root,h,sibling('sikh_rider_beard555'))}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c166-skinroots166-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'0b1a0a996bfb6c4d5e532676f694a898c767d8417eb154a487044b7b96da7034')
        info={'reference_beard':sibling('sikh_rider_strands556').build(bpy,head)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c166-skinroots166-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'0b1a0a996bfb6c4d5e532676f694a898c767d8417eb154a487044b7b96da7034')
        info={'reference_beard':sibling('sikh_rider_flow556').fit_study_coat(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c166-skinroots166-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'0b1a0a996bfb6c4d5e532676f694a898c767d8417eb154a487044b7b96da7034')
        info={'reference_beard':sibling('sikh_rider_flow556').model_lock_relief(bpy,head,root,h,sibling('sikh_rider_beard555'))}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c165-traced165-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'4021245dfee5e5d69e6db3e8edd0e9e9cdc37e9fd1c4db31af7c8c72b9de3713')
        info={'reference_beard':sibling('sikh_rider_flow556').seat_growth(bpy,head,root,h,sibling('sikh_rider_beard555'))}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c164-cheekfall164-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'bf525549ff43816684955902dd51bbda86b4e3baf6ae7abf75851858e38ad9d6')
        info={'reference_beard':sibling('sikh_rider_flow556').grow(bpy,head,root,h,sibling('sikh_rider_beard555'))}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c163-jawfall163-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'f2bcbdac80104e6ec25be3c94a7018574fa482ca04777d7844ea984d48ab3f43')
        info={'reference_beard':sibling('sikh_rider_beard_volume556').register_sideburn(bpy,head,root,h,sibling('sikh_rider_beard555'))}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c162-freegrowth162-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'25f17febbca63001993c00a870b138fa67c7f3d73f85bf675395b1b05b719c8e')
        info={'reference_beard':sibling('sikh_rider_beard_volume556').distribute_length(bpy,head,sibling('sikh_rider_beard555'))}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c161-fullwave161-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'5d6ce7af00344647046175ffe3dfa4b186fbe4429634ea80c19d88c6a20afecb')
        info={'reference_beard':sibling('sikh_rider_beard_volume556').terminal_groups(bpy)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c160-rooted160-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'7becd122d5823ae494d106114643a1c23d0df5da97f6567acad17e876525a70f')
        info={'reference_beard':sibling('sikh_rider_beard_volume556').inner_growth(bpy,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c159-sourcevolume159-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'1bf2ffc548a99952b522df745e99b24efc62a0a1e7a7e8d8e7f0749e387093df')
        info={'reference_beard':sibling('sikh_rider_beard_volume556').root_and_fray(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c158-swept158-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'cd0a5950062082ede4f676cb8db36b7987e0921ba0e759be23b8189707abaa80')
        info={'reference_beard':sibling('sikh_rider_beard_volume556').build(bpy,head,root,h,sibling('sikh_rider_beard555'))}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c157-mattefall157-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'9fe47e0faabaf54c9ccd093c48c1dd19d307c8ebd79c865ada060487c8783d6c')
        info={'reference_beard':sibling('sikh_rider_beard556').fibre_locks(bpy,sibling('sikh_rider_beard555'))}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c156-portraitlocks156-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'2829f6f8bbed1b3011c0f371a816e35469074e3cd4eb81978046f4d0c7109670')
        info={'reference_beard':sibling('sikh_rider_beard556').matte_locks(bpy,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c155-beardfall155-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'1a983434fb2bf88482c784645f07659b2f63c3628da18c5c2e8a3c6cd14679a7')
        groom=sibling('sikh_rider_beard556')
        info={'reference_beard':{**groom.lay_portrait_locks(bpy,sibling('sikh_rider_beard555'),root,h),
                                 **groom.lower_lip_growth(bpy,head,root,h)}}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c154-loosecurl154-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'a0f955407385283def94044b50bf5b62b25abebc3c26f0572f0bf5e4b5d05061')
        info={'reference_beard':sibling('sikh_rider_beard556').relax_free_ends(bpy)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c153-curlstudy153-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'fe40057fa728c1f06ab2a0c5bcc8f7511f029784936b9bcf6c3194e14d9f041d')
        info={'reference_beard':sibling('sikh_rider_beard556').loosen_perimeter(bpy,sibling('sikh_rider_beard555'))}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c152-lockfall151-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'75c3cefb1030b5407d4041e529e1a3f8f38a23d9a1daaafc85667ee75dddd4ff')
        info={'reference_beard':sibling('sikh_rider_beard556').portrait_locks(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c149-visibility149-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'451daf626b85ae96286d12b07acd9bbefde5d2722c04b01a7c0eb8d079200dfe')
        info={'reference_beard':sibling('sikh_rider_beard556').feather(bpy,head,sibling('sikh_rider_beard555'))}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c149-visibility149-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'451daf626b85ae96286d12b07acd9bbefde5d2722c04b01a7c0eb8d079200dfe')
        info={'original_face_control':sibling('sikh_rider_nasal_base555').original_fit(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c148-fairbase148-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'c469218351f3d17efe9f55bae7fcb037ab884259eccef73042d20bc02db8d5c3')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_base555').resolve_camera_occlusion(bpy,head)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c147-lining147-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'f5ca00bf9403ff631645f3e665e969f74f0b4d172d402746cacd596e117ad7a4')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_base555').fair_fitted_base(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c146-aperture146-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'1786a54902abc3f546b7b989827c68bb6f9014dadff707667e872a0edc230dce')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_base555').register_medial_lining(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c145-alarcurve145-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'a7a841f1341026cfe62475ec9db4cb55d86dd4d8df409262f2bc405ebb07d7c8')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_base555').seat_alar_roll(bpy,head)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c144-sillfit144-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'31e2bddfd2e8954cf1073089dd807ec5959b54fa688577dfa30f4fd9ca7f2b29')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_base555').turn_alar_sill(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c143-cartilage143-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'406c244930de57a9174eaf41008a28c51951b9c219c67b95510ca3f32fc07fb3')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_base555').locate_vestibules(bpy,head)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c142-sagittal142-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'c5ace3d7ca405e9b0c795d92b3e8e6671d7935baf2a6fd2ca9f91b46dd0ccff6')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_base555').scatter_at_sill(bpy,head)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c140-portraitskin140-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'5810bfec8102d1aa2ba002911247f65f3431730789551dec736163b2d319e473')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_base555').columellar_roll(bpy,head)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c140-portraitskin140-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'5810bfec8102d1aa2ba002911247f65f3431730789551dec736163b2d319e473')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_base555').thin_skin_lighting(bpy,head)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c139-nativetissue139-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'a5a55404b7cb18b2d2d4dec023dc43081eedd58ea9c646c12bbcc8998e33c583')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_base555').restore_photographic_skin(bpy,head)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c137-roundedbase137-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'03b2c3b6cb9e855e2e8d28371f71a7f7341e29ef18317ea25800a277d6765270')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_base555').native_tissue(bpy,head)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c137-roundedbase137-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'03b2c3b6cb9e855e2e8d28371f71a7f7341e29ef18317ea25800a277d6765270')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_base555').surface_gain(bpy,head,root,h,'surface-gain-137.npz','5ceade8246485ed4262f660e6b4e6e41405ac8af9d39afe85c8a689b0fb0761d')}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c136-skintone136-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'fc6c8342e31471c2026293e4550bd15c8b36da2fd59e07ffd076e9165c625ec5')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_base555').sculpt_base(bpy,head)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c134-skinresponse134-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'d5c0559007d2f156a5780319058bf595545904f9f45342cd516f513a0343872a')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_base555').fit_skin(bpy,head,root,h,continuous=True)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c134-skinresponse134-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'d5c0559007d2f156a5780319058bf595545904f9f45342cd516f513a0343872a')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_base555').fit_skin(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c133-pair133-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'1ae61fcf9c04efd0ab4a3c8a1a6d3b10a7ba2399b991433bb69ea6796f0f5153')
        info={'skin_response_targets':'Three known linear skin reflectances in both solved cameras. Existing head preserved.'}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c131-sill131-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'0e62d2315c4ebf812d1d19d899decaabf9a49d7eddfd6743a41edd16b7372bf7')
        info={'paired_nasal_support':sibling('sikh_rider_nasal_base555').diagnose(bpy,head)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c130-tissue130-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'37a41d914aab6e7bc38fd9ceea71301a0a1d6a379f72644a0349a3b31ef2ef68')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_pigment555').restore_cavity(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c127-nosesection127-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'0a15d754b4154f7404b590b13ed3e254543213860feb02d746cbeeb1af5c68d3')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_pigment555').matte_wall(bpy,head,root,h,tissue_mask=True)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c126-alarwall126-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'bf7aebcb51a53b8e5d2dcd0c5798439794672b6caf6a55257ef30b27baef825d')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_pigment555').contour_wall(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c126-alarwall126-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'bf7aebcb51a53b8e5d2dcd0c5798439794672b6caf6a55257ef30b27baef825d')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_pigment555').matte_wall(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c126-alarwall126-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'bf7aebcb51a53b8e5d2dcd0c5798439794672b6caf6a55257ef30b27baef825d')
        info={'nasal_section':sibling('sikh_rider_nasal_pigment555').sample_wall(bpy,head)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c124-registeredalar124-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'5d858ab614491c18776eed7614d0afa0aec24f7aee3838a1ec6d5e087de98d4d')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_pigment555').far_alar_wall(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c116-visibleboundary-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'0e01f02a24a1ada3cf7923d50bc517dcca871ee39947fd3514725c9c761f9be4')
        info={'registered_nasal_tissue':sibling('sikh_rider_nasal_pigment555').registered_form(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c105-sidewaves-dress/scene.blend').resolve() and phase=='continuous_follicles':
        h.checked(parent,'611ebf74732c6059426519a800c0f76a2b2de1cd7e8ded475e7a99d18298270e')
        info={'pinna_registration':sibling('sikh_rider_pinna555').register_to_actor(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c103-alarpigment-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'6df90cb48f2d82311c5c0ba06c40df2704764708d88c0a2f35ed34d1369c149e')
        info=sibling('sikh_rider_lateral555').register(bpy,head,root,sibling('sikh_rider_beard555'),h)
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c100-roundedlocks-dress/scene.blend').resolve() and phase=='groom_surface_flow':
        h.checked(parent,'4475ef6d7aa07be70c04da23d8bb154d4184d8ee1a19b99acfd90c9f720849d8')
        info={'exposed_face_pigment':sibling('sikh_rider_nasal_pigment555').correct(bpy,head,root,h)}
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c76-lobuleoutline-dress/scene.blend').resolve() and phase=='tapered_wave_groups':
        h.checked(parent,'9d2027ed2a7467bd42ffe571fcacb4a08d78b3d94d7cc01e6096d7f9173260ea')
        info=sibling('sikh_rider_underchin555').broaden(bpy,head,sibling('sikh_rider_beard555'))
    elif parent==(root/'.runtime/factory-native/sikh552-rider-face-turban-c45-chincoat-dress/scene.blend').resolve() and phase=='continuous_follicles':
        info=sibling('sikh_rider_sideburn555').groom(bpy,head,root,parent,h)
        info['auricle']=sibling('sikh_rider_auricle555').graft(bpy,head,root,h)
    elif parent==c27.resolve() and phase in ('groom_surface_flow','tapered_wave_groups','continuous_follicles'):
        h.checked(parent,'10a03b1f209feb59d493e5e956fbb916bf0ce21e9c0429d8b18d18c463830d50')
        beard_unit=sibling('sikh_rider_beard555')
        info=beard_unit.registered(bpy,head,root,h) if phase=='tapered_wave_groups' else beard_unit.transform(bpy,head,phase)
    elif phase in ('continuous_follicles','tapered_wave_groups','groom_surface_flow'):
        if parent!=(root/'.runtime/factory-native/sikh552-rider-face-turban-c21-cheek-dress/scene.blend').resolve():raise ValueError('SOURCE_IS_NOT_RETAINED_C21')
        h.checked(parent,'447a5175f08148379295378e8f2d23dfca4cd41746884a123954493aaa1c15eb')
        info=sibling('sikh_rider_fibre554').grow(bpy,head,beard,variant=('continuous_follicles','tapered_wave_groups','groom_surface_flow').index(phase))
    elif parent!=c27.resolve() and phase in ('cotton_material_path','garment_drape_finish','dressed_endpoint_review'):
        info=sibling('sikh_rider_tail555').fit(bpy,head,crown,root,parent,h,phase,sibling)
    else:
        info=sibling('sikh_rider_cotton554').apply(bpy,head,crown,root,parent,h,phase)
    bpy.context.view_layer.update()
    objects=[o for o in bpy.context.scene.objects if (o==head or o.name.startswith(('Beard |','Moustache |'))) and not o.hide_render]
    # An unqualified covered pose must not dictate the exposed actor's anatomy.
    # Keep its signed clearance for diagnosis. Enforce it on the actual cover.
    safe=hair.clearance(bpy,crown,objects,Vector,BVHTree,np,require_clear=phase=='garment_drape_finish')
    old=json.loads((parent.parent/'patch-evidence.json').read_text())
    for k in ('terminal','section','probe','plane_y'):
        info.setdefault(k,old[k])
    slices={}
    for key in crown.data.shape_keys.key_blocks:
        if key.name in ('Uncovered','Cover tucked above left ear'):
            port=int(crown.get('seam_start555',82));anchor=[key.data[port+j].co[:] for j in range(11)]
            slices[key.name]=anchor+[p.co[:] for p in list(key.data)[56175:]]
    info.update(phase=phase,cloth_controls=slices,central_hair_clearance=safe,registered_samples=2650)
    h.report(out,'patch-evidence.json',info);h.report(out,'snapshot.json',h.snapshot(bpy));h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),check_existing=False,compress=True)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
