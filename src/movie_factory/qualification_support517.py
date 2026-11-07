"""Independent evidence consumers; no native authoring or artistic promotion."""
import json
import re
import sqlite3
from contextlib import closing
from pathlib import Path
import numpy as np
from . import production_knowledge as p,review_control as rc

def need(ok,reason):
    if not ok:raise ValueError('QUALIFICATION517_'+reason)

def frame_clock(mapping,source_fps,output_fps,playback_rate=1):
    need(len(mapping)>=2 and source_fps>0 and output_fps>0 and playback_rate>0,'CLOCK_INPUT')
    rows=[]
    for a,b in zip(mapping,mapping[1:]):
        source=(b['frame']-a['frame'])/source_fps;output=(b['index']-a['index'])/output_fps
        need(output>0 and source>=0,'CLOCK_ORDER')
        rows.append(abs(source-output*playback_rate)<=1e-9)
    return dict(full_speed_clock_usable=playback_rate==1 and all(rows),
                matching_intervals=sum(rows),intervals=len(rows),
                source_span=(mapping[-1]['frame']-mapping[0]['frame'])/source_fps,
                output_span=(mapping[-1]['index']-mapping[0]['index'])/output_fps,
                scope='Native frame mapping only; no motion fluidity qualification.')

def orthographic_witness(camera,points,projected,rays):
    """Outer NumPy transform, independently of bpy_extras projection code."""
    need(camera['type']=='ORTHO' and camera['width']==camera['height']
         and camera['pixel_aspect']==[1.,1.] and camera['shift_x']==camera['shift_y']==0,'WITNESS_SCOPE')
    matrix=np.asarray(camera['world'],float);inverse=np.linalg.inv(matrix)
    xyz=np.asarray(points,float);local=np.c_[xyz,np.ones(len(xyz))] @ inverse.T
    expected=np.c_[local[:,:2]/camera['ortho_scale']+.5,-local[:,2]]
    got=np.asarray(projected,float);pixel_error=float(np.max(np.abs(expected[:,:2]-got[:,:2]))*camera['width'])
    depth_error=float(np.max(np.abs(expected[:,2]-got[:,2])))
    directions=np.asarray(rays,float);direction=-matrix[:3,2];direction/=np.linalg.norm(direction)
    ray_error=float(np.max(np.abs(directions-direction)))
    # Blender's Vector arithmetic is float32 at world offsets near30m. Short
    # clipped rays amplify position ULPs when normalized. Derive the bound per
    # ray, cap it at1e-4, and retain strict independent screen/depth checks.
    depth=-local[:,2];near=camera.get('clip_start',0)
    length=np.maximum(np.where(depth>near,depth-near,np.abs(depth)),.001)
    scale=max(1.,float(np.max(np.abs(xyz))),float(np.max(np.abs(matrix[:3,3]))))
    bounds=np.minimum(1e-4,8*np.finfo(np.float32).eps*scale/length)
    rays_ok=bool(np.all(np.max(np.abs(directions-direction),axis=1)<=bounds))
    return dict(status='PASS' if pixel_error<=.01 and depth_error<=1e-5 and rays_ok else 'FAIL',
        max_pixel_error=pixel_error,max_depth_error_metres=depth_error,max_parallel_ray_error=ray_error,
        ray_quantization_bound_min=float(bounds.min()),ray_quantization_bound_max=float(bounds.max()))

def verify_native(root,run_binding):
    """Only actual current canonical returned worker records qualify transport."""
    root=Path(root);rc.binding(root,run_binding);run=p.read_json(root,run_binding['path'])
    with closing(sqlite3.connect((root/'.runtime/factory-entry.sqlite3').as_uri()+'?mode=ro',uri=True)) as con:
        row=con.execute('SELECT record FROM native_runs WHERE id=?',(run['id'],)).fetchone()
        saved=[json.loads(x[0]) for x in con.execute('SELECT record FROM native_runs WHERE task=? AND cycle=? AND step=?',
            (run['task'],run['cycle'],'save'))]
        need(len(saved)==1 and saved[0]['status']=='RETURNED' and saved[0]['artifacts']['native']==run['parent'],'SAVE_PROBE_LINEAGE')
        review=con.execute('SELECT record FROM native_reviews WHERE run=?',(saved[0]['id'],)).fetchone()
        need(review and json.loads(review[0])['verdict']=='PASS'
             and json.loads(review[0])['run_digest']==p.digest(saved[0]),'REVIEWED_SAVE_REQUIRED')
    need(row and json.loads(row[0])==run and run['status']=='RETURNED','CANONICAL_NATIVE_RECORD')
    from .native_admission import engine_digest
    need(run['handler_digest']==saved[0]['handler_digest']==engine_digest(),'NATIVE_PRODUCER_CODE_CHANGED')
    source=saved[0]['parent'];rc.binding(root,source)
    need(source==dict(path='.runtime/factory-native/grip508-c556-gripTarget/scene.blend',
        sha256='0f3e7357de7681f33d290be69c6b0c53a5a0853874253e712ea2d11338f17924'),'QUALIFIED_SOURCE_SCOPE')
    need(set(run['artifacts'])>={'frame','frames','ownership517','dense517','snapshot','dependencies','scripts'},'PRODUCER_OUTPUT_COVERAGE')
    for b in [run['parent'],*run['artifacts'].values()]:rc.binding(root,b)
    report=p.read_json(root,run['artifacts']['ownership517']['path'])
    frames=p.read_json(root,run['artifacts']['frames']['path'])
    if isinstance(frames,dict):frames=frames['frames']
    need(len(frames)==1 and frames[0]['frame']==276 and frames[0]['view']=='grip508_palmar'
         and frames[0]['engine']=='BLENDER_EEVEE' and frames[0]['sha256']==run['artifacts']['frame']['sha256'],'ACTUAL_RENDER_CONDITIONS')
    need(report['frame']==report['source_only_marker']==276 and not report['artistic_acceptance'],'STATIC_ONLY_SCOPE')
    need(report['dense_readback']['sha256']==run['artifacts']['dense517']['sha256'],'DENSE_OUTPUT_BINDING')
    owners=dict(body='MF coherent Nihang body',hand='502 UNBOUND static fist target',
                wrist_bridge='504 static wrist bridge input',shaft='leader spear shaft')
    for key,name in owners.items():need(report['before'][key]['owner']==name,'WRONG_VISIBLE_OWNER')
    dense=np.load(root/run['artifacts']['dense517']['path'],allow_pickle=False)
    geometry_changes={};restore_errors={};witnesses={}
    for key in ['body','hand','wrist_bridge']:
        before=dense['before__'+key];after=dense['restored__'+key];moved=dense['perturbed__'+key]
        need(before.shape==after.shape and len(before)==report['before'][key]['vertices']
             and len(moved)==report['perturbed'][key]['vertices'],'DENSE_VERTEX_COVERAGE')
        need(all(np.isfinite(v).all() for v in [before,after,moved]),'NONFINITE_NATIVE_READBACK')
        error=float(np.max(np.abs(before-after)));restore_errors[key]=error;need(error<=1e-5,'RESTORATION_DRIFT')
        a,b=report['before'][key],report['restored'][key]
        need(a['source_geometry_sha256']==b['source_geometry_sha256'],'SOURCE_DATA_MUTATION')
        need(np.array_equal(before[a['sample_indices']],np.asarray(a['points'])),'SAMPLE_OWNERSHIP_MISMATCH')
        same_topology_count=before.shape==moved.shape
        # Evaluated booleans can change vertex count/order. Index subtraction
        # would manufacture displacement; identify that limit explicitly.
        geometry_changes[key]=dict(changed=not np.array_equal(moved,before),
            baseline_vertices=len(before),control_vertices=len(moved),
            identical_geometry=np.array_equal(moved,before),
            correspondence='NOT_QUALIFIED' if not np.array_equal(moved,before) else 'IDENTICAL_ARRAY',
            displacement_metres=0. if np.array_equal(moved,before) else None,
            topology_count_changed=not same_topology_count)
        witnesses[key]=orthographic_witness(report['before']['_camera'],a['points'],a['projection'],a['ray_directions'])
        need(witnesses[key]['status']=='PASS','INDEPENDENT_COORDINATE_WITNESS')
    need(report['restoration']['status']=='PASS' and all(report['restoration']['checks'].values()),'NATIVE_RESTORE_GUARD')
    need(geometry_changes['body']['changed'] and geometry_changes['hand']['identical_geometry']
         and geometry_changes['wrist_bridge']['identical_geometry'],'CONTROL_RESPONSE')
    return dict(status='PASS',scope='Exact source276fixed palmar512orthographic technical ownership/restoration only.',
        run=run_binding,source=source,saved_source=run['parent'],witnesses=witnesses,restore_max_metres=restore_errors,
        control_geometry_response=geometry_changes,
        moving_grip='NOT_QUALIFIED: actual visible fist/bridge do not follow the arm perturbation.',
        whole_influence_graph='NOT_QUALIFIED: four scoped owners/three bones, not every actor dependency.',
        artistic_acceptance=False,full_speed_perception=False)

def plan_pointer(text):
    need('RELEASE_01_STATUS.json' in text and 'canonical pointer' in text,'CURRENT_POINTER_REQUIRED')
    need(not re.search(r'^(?:\*\*)?Current focus(?:\d+|\s*,)',text,re.MULTILINE),'AMBIGUOUS_OLD_CURRENT_SUMMARY')
    return True

def active_packet(root):
    """Build from current canonical records; the exported snapshot grants nothing."""
    from . import production_governance as g,output_review485 as o,qualification517 as q
    root=Path(root)
    plan_pointer((root/'docs/planning/RELEASE_01_PLAN.md').read_text())
    def bind(path):return dict(path=path,sha256=p.file_hash(root/path))
    status=p.read_json(root,'docs/planning/RELEASE_01_STATUS.json')
    tasks={}
    with closing(sqlite3.connect((root/'.runtime/factory-entry.sqlite3').as_uri()+'?mode=ro',uri=True)) as con:
        state=g.snapshot(con)
        for name in ['sikh335-supporting-appearance','workflow517-native-evidence']:
            row=con.execute('SELECT state FROM events WHERE task=? ORDER BY seq DESC LIMIT 1',(name,)).fetchone()
            need(row,'ACTIVE_TASK_MISSING');value=json.loads(row[0]);progress=g.task_progress(state,name)
            tasks[name]=dict(cycle=value['cycle'],maximum=value['max_corrections'],stage=value['stage'],
                governance={key:progress[key] for key in ['decision','spent','remaining','blocked_features','retirement']})
        calls=[e for e in o.events(con) if e['kind']=='call_closed' and e['data']['call'].startswith('workflow517-')]
    need(len(calls)<=8,'ACTIVE_CALL_BUDGET')
    bindings={name:bind(path) for name,path in dict(status='docs/planning/RELEASE_01_STATUS.json',
        plan='docs/planning/RELEASE_01_PLAN.md',authority='results/workflow517/DIRECTOR517.md',
        native_extension='results/workflow517/native/DIRECTOR_EXTENSION.md',capability='results/workflow517/CAPABILITY_FINAL.json',
        principles='results/workflow517/principles.json',campaign='results/workflow517/campaign.json',
        model='docs/engineering-intelligence/ACTIVE_MODEL_DIRECTIVE.json').items()}
    active=q.policy(root);need(active and active.get('protocol'),'ACTIVE_PROTOCOL_REQUIRED')
    bindings['protocol']=bind(status['workflow517_qualification']['protocol'])
    need(bindings['protocol']==active['protocol'],'CONTEXT_PROTOCOL_CONFLICT')
    return dict(version=1,exchange=status['substantive_exchange_count'],next=status['current_next_action'],
        sources=bindings,tasks=tasks,
        inference=dict(maximum=8,closed=len(calls),returned=sum(e['data']['status']=='RETURNED' for e in calls),remaining=8-len(calls)),
        capability=p.read_json(root,bindings['capability']['path']),
        history='Raw failures, stages, full outputs and authority remain source-linked on disk. Rebuild this packet after state/source changes.',
        snapshot_is_not_authority=True,production_item9_authorized=False)

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('operation',choices=['current']);args=parser.parse_args()
    print(json.dumps(active_packet(Path.cwd()),indent=2))
