"""Fit one continuous turban end to the qualified rider's actual seated shoulder."""
import importlib.util
import json
from pathlib import Path

import numpy as np


PARENT='a73ce523605633be667c96b2199a3ddb4af12c910b59ae00b93f88e3e08af11f'
CLOTH_SEED='4e11ca970356400207580ad663540980c8bcb4c2035708902d0ec9a056579f36'
COAT='Rider | continuous tailored riding coat'
LEATHER='Rider | cut leather band'


def fit_drape(seed, front_depth):
    spec = importlib.util.spec_from_file_location("mounted_textile_fit",
        Path(__file__).with_name("rider_cloth_solver578.py"))
    solver = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(solver)
    return solver.solve(seed, front_depth)


def build(out,root,parent,control,h,*,measured_tuck=False,folded_fall=False,neck_form=False):
    import bpy
    from mathutils import Vector, Matrix
    from mathutils.bvhtree import BVHTree
    h.checked(parent,PARENT)
    seed_path=root/'results/sikh575-body/shoulder-pattern.json';h.checked(seed_path,CLOTH_SEED)
    source=Path(__file__).with_name('sikh_rider_shamla574.py')
    spec=importlib.util.spec_from_file_location('one_piece_shamla',source)
    textile=importlib.util.module_from_spec(spec);spec.loader.exec_module(textile)
    released,covered=textile.validated_panel(json.loads(seed_path.read_text()))
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('MOUNTED_SHAMLA_DRIVER')
    scene=bpy.context.scene;scene.frame_set(13)
    rig=bpy.data.objects['Sikh265 coherent MPFB male.rig']
    for bone,basis in json.loads(scene['jacket576_poses'])['13'].items():
        rig.pose.bones[bone].matrix_basis=Matrix(basis)
    bpy.context.view_layer.update()
    crown=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    mesh=crown.data;keys=mesh.shape_keys.key_blocks
    to_cloth=crown.matrix_world.inverted()
    dg=bpy.context.evaluated_depsgraph_get()
    garment=[];surfaces=[];fitting_meshes={}
    for name in (COAT,LEATHER,'Rider | band fittings','Rider | buckle and stitching','Rider | wrapped inner collar'):
        ob=bpy.data.objects[name].evaluated_get(dg)
        matrix=to_cloth@ob.matrix_world
        verts=[matrix@v.co for v in ob.data.vertices]
        faces=[tuple(f.vertices) for f in ob.data.polygons]
        surfaces.append(BVHTree.FromPolygons(verts,faces))
        ob.data.calc_loop_triangles()
        triangles=np.array([tuple(t.vertices) for t in ob.data.loop_triangles],dtype='i')
        xyz=np.asarray(verts,dtype='f')
        keep=(xyz[:,0]>-3)&(xyz[:,0]<.35)&(xyz[:,2]>-5)&(xyz[:,2]<.20)&(xyz[:,1]<1.2)
        triangles=triangles[keep[triangles].any(axis=1)]
        used,lookup=np.unique(triangles.ravel(),return_inverse=True)
        fitting_meshes[f'v{len(garment)}']=xyz[used]
        fitting_meshes[f'f{len(garment)}']=lookup.astype('i').reshape(-1,3)
        garment.append(name)
    def front(x,z):
        hits=[surface.ray_cast(Vector((x,-6,z)),Vector((0,1,0)),12)[0] for surface in surfaces]
        return min((hit.y for hit in hits if hit is not None),default=None)
    atlas_x=np.linspace(-2.65,-.07,86);atlas_z=np.linspace(-4.6,-.78,118)
    depths=[[front(x,z) for x in atlas_x] for z in atlas_z]
    h.report(out,'contact-chart.json',dict(x=atlas_x.tolist(),z=atlas_z.tolist(),y=depths,parent=PARENT))
    released=fit_drape(released,front).astype('f')
    if not np.array_equal(released[0],covered[0]):raise ValueError('MOUNTED_SHAMLA_GATHER')
    first=textile.CROWN
    links={}
    for edge in mesh.edges:
        a,b=sorted(edge.vertices)
        if a<first<=b:links[b]=a
    if sorted(links)!=list(range(first,first+11)):raise ValueError('MOUNTED_SHAMLA_SEAM')
    seam=[links[i] for i in sorted(links)]
    original=np.array([v.co[:] for v in keys[0].data],dtype='f')
    for key in keys:
        coords=np.array([v.co[:] for v in key.data],dtype='f')
        if key.name=='Cover tucked above left ear':panel=covered
        elif np.max(np.abs(coords[first:]-original[first:]))<1.e-5:panel=released
        else:raise ValueError('MOUNTED_SHAMLA_UNKNOWN_ENDPOINT')
        coords[seam]=panel[0];coords[first:]=panel[1:].reshape(-1,3)
        key.data.foreach_set('co',coords.ravel())
        if key==keys[0]:mesh.vertices.foreach_set('co',coords.ravel())
    textile.dress_cotton(bpy,mesh,first)
    spec=importlib.util.spec_from_file_location('seated_cotton',Path(__file__).with_name('rider_fabric578.py'))
    fabric=importlib.util.module_from_spec(spec);spec.loader.exec_module(fabric)
    import hashlib
    fit_record=root/'results/sikh578-rider/seated-bearing-377.json'
    h.checked(fit_record,'a29062b10479fba4417ac7fe8aaba0c4fb5883394a666a7816d5ec53181d42da')
    frozen=json.loads(fit_record.read_text())
    cut=root/'results/sikh578-rider/seated-bearing-377.npz';h.checked(cut,frozen['pattern']['sha256'])
    if hashlib.sha256(np.asarray(released,dtype='<f4').tobytes()).hexdigest()!=frozen['coarse_control_sha256'] or frozen['approved_parent']!=PARENT:
        raise ValueError('MOUNTED_SEATED_CONTROL_CHANGED')
    if frozen['crossings']!={'released':0,'covered':0}:raise ValueError('MOUNTED_SEATED_INTERSECTION')
    fit=np.load(cut,allow_pickle=False);actual=fit['released'];wrapped=fit['covered']
    if not np.array_equal(wrapped[0,::3],covered[0]) or not np.array_equal(wrapped[-1,::3],covered[-1]):
        raise ValueError('MOUNTED_SEATED_WRONG_TUCK')
    settling=dict(frozen_fit=frozen,control='C373 local gravity simulation, fitted against its exact collision chart')
    pocket_evidence=None;anchor=None
    if measured_tuck:
        spec=importlib.util.spec_from_file_location('rider_measured_temples',Path(__file__).with_name('rider_pocket578.py'))
        pocket_mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(pocket_mod)
        edge=root/'results/sikh578-rider/free-hem-384.npz'
        h.checked(edge,'2ef22c3dec47f16f922894288e3cf06de8f52ec267e8c0dd2e674bb48485ae36')
        actual=actual+.72*(np.load(edge,allow_pickle=False)['released']-actual)
        cotton=mesh.materials[-1].node_tree.nodes.get('Principled BSDF')
        cotton.inputs['Sheen Weight'].default_value=.32
        cotton.inputs['Roughness'].default_value=.86
        volume,shell,skin=pocket_mod.pocket(bpy,crown,first,out)
        pattern=root/'results/sikh578-rider/two-sided-fit-384.npz'
        h.checked(pattern,'d19e4cef9e3abec377c9922b71d06ccca8fa9f4ea3ec94a5bc8bf82a642ed91d')
        wrapped=np.load(pattern,allow_pickle=False)['covered']
        gather_path=root/'results/sikh578-rider/buried-gather-study.npz'
        h.checked(gather_path,'017c6646ccbb625455eef9b90fd1deecc4c29014d31a1a1c220c464fd98ef5d9')
        gather=np.load(gather_path,allow_pickle=False);anchor=gather['original']
        actual[:24]=gather['released'][:24];wrapped[:24]=gather['covered'][:24]
        route_path=root/'results/sikh578-rider/turned-weft-388.npz'
        h.checked(route_path,'b1684a47b475260d46e59ff22ce400b6bd7b137cde42380089a253f2073920e9')
        route=np.load(route_path,allow_pickle=False)
        actual[:20]=route['released'][:20];wrapped[:20]=route['covered'][:20]
        for key in keys:
            for index,point in zip(seam,anchor):key.data[index].co=point
        for index,point in zip(seam,anchor):mesh.vertices[index].co=point
        mesh.update()
        spec=importlib.util.spec_from_file_location('rider_temple_turn',Path(__file__).with_name('rider_temples578.py'))
        temple=importlib.util.module_from_spec(spec);spec.loader.exec_module(temple)
        rest,backing=temple.inner_turn(crown,first,skin,wrapped)
    if folded_fall:
        fall=root/'results/sikh578-rider/supported-turn.npz'
        if neck_form:
            fall=root/'results/sikh578-rider/diagonal-returned-tip.npz'
        h.checked(fall,'92c922dfa0af819e1f919d9ef27e67972bf016d1cc4ddb83df2d8fab4ede2ce5' if neck_form else 'cbc54460e12704b97bd1dfcb8dfa141b5d19370b13b8399b41c0b075b62f2543')
        actual=np.load(fall,allow_pickle=False)['released']
        cheek=root/'results/sikh578-rider/worn-weft-final.npz'
        if neck_form:
            cheek=root/'results/sikh578-rider/continuous-cheek-line.npz'
        h.checked(cheek,'c39fe6842a8bc1c6ed07ed74a5029e5daf4af595f2ae67bfb96874d18fd9dd07' if neck_form else 'df7c8011ff13df8d0ab09b7c9f5ef7ea6fe19db87bfda058a06e0f39b89b7ac0')
        wrapped=np.load(cheek,allow_pickle=False)['covered']
        spec=importlib.util.spec_from_file_location('mounted_face_envelope',Path(__file__).with_name('rider_mounted_face578.py'))
        face_fit=importlib.util.module_from_spec(spec);spec.loader.exec_module(face_fit)
        spec=importlib.util.spec_from_file_location('wardrobe_pressure',Path(__file__).with_name('rider_dressed_cover578.py'))
        dressing=importlib.util.module_from_spec(spec);spec.loader.exec_module(dressing)
        key=keys['Cover tucked above left ear'];value=key.value
        objects=dressing.tuck_hair(bpy,crown,key,fold_ends=neck_form)
        try:
            key.value=1.;bpy.context.view_layer.update()
            if neck_form:
                wrapped,groom_clearance=face_fit.fit(bpy,crown,wrapped,fabric.layout,out,dressing=dressing,fit_existing=True)
            else:
                groom_clearance=dict(after=face_fit.fit(bpy,crown,wrapped,fabric.layout,out,measure_only=True),worn_beard=True)
            groom_clearance['dressed_objects']=objects
        finally:
            key.value=value;bpy.context.view_layer.update()
        cover_key=keys['Cover tucked above left ear']
        for index in np.flatnonzero(np.any(rest!=backing,axis=1)):
            cover_key.data[int(index)].co=rest[index]
        rest,backing=temple.inner_turn(crown,first,skin,wrapped)
    verified=fabric.attach(bpy,scene,crown,first,seam,actual,wrapped,mesh.materials[-1],anchor=anchor)
    if measured_tuck:
        spec=importlib.util.spec_from_file_location('mounted_cotton_uv',Path(__file__).with_name('rider_cloth_uv578.py'))
        textile_uv=importlib.util.module_from_spec(spec);spec.loader.exec_module(textile_uv)
        textile_uv.assign(bpy,bpy.data.objects['Shamla | evaluated textile pattern'],*actual.shape[:2],root,h)
        if neck_form:
            textile_uv.finish_folds(mesh.materials[-1])
        shell,lip,pocket_evidence=temple.outer_lap(bpy,crown,first,rest,backing)
        vertices,ff=fabric.layout(wrapped)
        tail=[f for f in ff if min(f)>=len(vertices)-27*wrapped.shape[1]]
        distal=BVHTree.FromPolygons([Vector(v) for v in vertices],tail)
        pocket_evidence['intersecting_vertices']={label:[list(tail[k]) for _,k in ob.overlap(distal)] for label,ob in [('backing',shell),('overlap',lip),('skin',skin)]}
        pocket_evidence.update(distal_crown_intersections=len(shell.overlap(distal)),
            distal_lip_intersections=len(lip.overlap(distal)), distal_skin_intersections=len(skin.overlap(distal)))
    # The crown keeps its original padded thickness. The closely gathered
    # voile uses its own fine edge thickness at the shared seam and folds.
    group=crown.vertex_groups.new(name='Crown padding only')
    group.add(sorted(set(range(first))-set(seam)),1.,'REPLACE')
    solid=crown.modifiers.get('Cotton thickness')
    if solid:
        solid.vertex_group=group.name;solid.thickness_vertex_group=.18
    mesh.update()
    scene['mounted_shamla578']=True
    report=dict(fitting_surfaces=garment,source_native=PARENT,seam_vertices=seam,head_scale=crown.matrix_world.to_scale()[:],native_paths=dict(released=released.tolist(),covered=covered.tolist()))
    textile_points=[]
    for i,row in enumerate(released):
        distances=[]
        for point in row:
            hit=min((ans[3] for surface in surfaces if (ans:=surface.find_nearest(Vector(point)))[0] is not None),default=None)
            distances.append(float(hit)*report['head_scale'][0] if hit is not None else None)
        textile_points.append(distances)
    report['nearest_clothing_m']=textile_points
    v,faces=fabric.layout(actual)
    sheet=BVHTree.FromPolygons([Vector(p) for p in v],faces)
    report['released_garment_intersections']={name:len(surface.overlap(sheet)) for name,surface in zip(garment,surfaces)}
    np.savez_compressed(out/'mounted-fitting-surfaces.npz',**fitting_meshes)
    if folded_fall:report['mounted_groom_clearance']=groom_clearance
    if pocket_evidence:report['current_tuck']=pocket_evidence
    report['native_render_paths']=dict(released=actual.tolist(),covered=wrapped.tolist())
    report['cotton_simulation']=dict(samples=settling,sewn_surface=verified)
    report['actual_clothing_distances_m']=[[min(surface.find_nearest(Vector(point))[3] for surface in surfaces)*report['head_scale'][0] for point in row] for row in actual]
    spec=importlib.util.spec_from_file_location('mounted_section',Path(__file__).with_name('rider_section578.py'))
    cutaway=importlib.util.module_from_spec(spec);spec.loader.exec_module(cutaway)
    report['evaluated_sections']=cutaway.sections(bpy,crown,keys,mesh.materials[-1],float(np.median(wrapped[-1,24:,2])) if folded_fall else float(np.median(wrapped[-1,:,2])))
    if measured_tuck:
        spec=importlib.util.spec_from_file_location('covered_ear_sight',Path(__file__).with_name('rider_cloth_sight578.py'))
        sight=importlib.util.module_from_spec(spec);spec.loader.exec_module(sight)
        report['ear_camera_occlusion']=sight.check(bpy,crown,keys['Cover tucked above left ear'],wrapped,mesh.materials[-1])
        volume,source_shell,source_skin=pocket_mod.pocket(bpy,crown,first,out,negative=True)
        report['source_gather']={}
        for name,grid in [('released',actual),('covered',wrapped)]:
            verts,ff=fabric.layout(grid);near=[f for f in ff if max(f)<17*11+4*31]
            sheet=BVHTree.FromPolygons([Vector(p) for p in verts],near)
            report['source_gather'][name]=dict(skin_face_pairs=len(source_skin.overlap(sheet)),wrap_face_pairs=len(source_shell.overlap(sheet)),
                source_skin_material_faces=[list(near[b]) for a,b in source_skin.overlap(sheet)],source_wrap_material_faces=[list(near[b]) for a,b in source_shell.overlap(sheet)])

    report['crown_local_to_world']=[list(row) for row in crown.matrix_world]
    for name,data in [('patch-evidence',report),('snapshot',h.snapshot(bpy)),('dependencies',control.dependencies(bpy,root)),('script-diagnostics',control.script_diagnostics(bpy))]:
        h.report(out,name+'.json',data)
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['contact-chart.json','scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
