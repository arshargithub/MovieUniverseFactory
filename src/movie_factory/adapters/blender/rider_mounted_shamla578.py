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


def build(out,root,parent,control,h):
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
    garment=[];surfaces=[]
    for name in (COAT,LEATHER,'Rider | band fittings','Rider | buckle and stitching','Rider | wrapped inner collar'):
        ob=bpy.data.objects[name].evaluated_get(dg)
        matrix=to_cloth@ob.matrix_world
        verts=[matrix@v.co for v in ob.data.vertices]
        faces=[tuple(f.vertices) for f in ob.data.polygons]
        surfaces.append(BVHTree.FromPolygons(verts,faces))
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
    fit_record=root/'results/sikh578-rider/seated-cut-374.json'
    h.checked(fit_record,'0e633bffe0dfbf2de466b2b73a7d56cfc58ab6cc2993b9870ee32b404af7fcf8')
    frozen=json.loads(fit_record.read_text())
    cut=root/'results/sikh578-rider/seated-cut-374.npz';h.checked(cut,frozen['pattern']['sha256'])
    if hashlib.sha256(np.asarray(released,dtype='<f4').tobytes()).hexdigest()!=frozen['coarse_control_sha256'] or frozen['approved_parent']!=PARENT:
        raise ValueError('MOUNTED_SEATED_CONTROL_CHANGED')
    if frozen['crossings']!={'released':0,'covered':0}:raise ValueError('MOUNTED_SEATED_INTERSECTION')
    fit=np.load(cut,allow_pickle=False);actual=fit['released'];wrapped=fit['covered']
    if not np.array_equal(wrapped[0,::3],covered[0]) or not np.array_equal(wrapped[-1,::3],covered[-1]):
        raise ValueError('MOUNTED_SEATED_WRONG_TUCK')
    settling=dict(frozen_fit=frozen,control='C373 local gravity simulation, fitted against its exact collision chart')
    verified=fabric.attach(bpy,scene,crown,first,seam,actual,wrapped,mesh.materials[-1])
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
    report['native_render_paths']=dict(released=actual.tolist(),covered=wrapped.tolist())
    report['cotton_simulation']=dict(samples=settling,sewn_surface=verified)
    report['actual_clothing_distances_m']=[[min(surface.find_nearest(Vector(point))[3] for surface in surfaces)*report['head_scale'][0] for point in row] for row in actual]
    report['crown_local_to_world']=[list(row) for row in crown.matrix_world]
    for name,data in [('patch-evidence',report),('snapshot',h.snapshot(bpy)),('dependencies',control.dependencies(bpy,root)),('script-diagnostics',control.script_diagnostics(bpy))]:
        h.report(out,name+'.json',data)
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['contact-chart.json','scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
