"""Source-bound camera-only coverage. No actor, light, material or motion edits."""
import json, math
from pathlib import Path

CASE = 'results/shot424/camera-case.json'
VIEWS = {'shot424_approach', 'shot424_bridge', 'shot424_leader'}
RANGES = {'shot424_approach': (84,108), 'shot424_bridge': (276,293), 'shot424_leader': (294,367)}

def case():
    root=Path(__file__).resolve().parents[4]
    data=json.loads((root/CASE).read_text())
    if set(data)!={'version','profiles'} or data['version']!=1 or set(data['profiles'])!=VIEWS:
        raise ValueError('SHOT424_CASE_FIELDS')
    for name,p in data['profiles'].items():
        if set(p)!={'tracking','location','target','lens'} or p['tracking'] not in {'world','bike'}:
            raise ValueError('SHOT424_PROFILE_FIELDS')
        for key in ['location','target']:
            if not isinstance(p[key],list) or len(p[key])!=3 or any(type(x) not in (int,float) or not math.isfinite(x) or abs(x)>200 for x in p[key]):
                raise ValueError('SHOT424_COORDINATES')
        if type(p['lens']) not in (int,float) or not math.isfinite(p['lens']) or not 24<=p['lens']<=100:
            raise ValueError('SHOT424_LENS')
    return data

def frame_allowed(view, frame):
    return view in RANGES and type(frame) is int and RANGES[view][0]<=frame<=RANGES[view][1]

def camera(bpy,view):
    from mathutils import Vector
    p=case()['profiles'][view]
    data=bpy.data.cameras.new('424 '+view);data.type='PERSP';data.lens=p['lens']
    data.sensor_fit='VERTICAL';data.sensor_height=36;data.clip_start=.05;data.clip_end=500
    ob=bpy.data.objects.new(data.name,data);bpy.context.scene.collection.objects.link(ob)
    location=Vector(p['location'])
    if p['tracking']=='bike':location+=bpy.data.objects['BIKE travel owner'].matrix_world.translation
    target=Vector(p['target']);ob.location=location
    ob.rotation_euler=(target-location).to_track_quat('-Z','Y').to_euler()
    return ob

def landmarks(bpy,camera):
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector
    scene=bpy.context.scene
    def point(p):
        q=world_to_camera_view(scene,camera,Vector(p))
        return [float(q.x),float(q.y),float(q.z)]
    result={}
    for name in ['BIKE travel owner','mounted leader','horse.rig']:
        result[name]=point(bpy.data.objects[name].matrix_world.translation)
    horse=bpy.data.objects['horse'];ev=horse.evaluated_get(bpy.context.evaluated_depsgraph_get());m=ev.to_mesh()
    projected=[point(ev.matrix_world@v.co) for v in m.vertices];ev.to_mesh_clear()
    result['horse_projected_bounds']=[[min(p[k] for p in projected),max(p[k] for p in projected)] for k in range(3)]
    result['crowd']={o.name:point(o.matrix_world.translation) for o in bpy.data.objects if o.name.startswith('FOOT WARRIOR ')}
    result['view_camera']=dict(location=list(camera.location),lens=camera.data.lens,sensor_fit=camera.data.sensor_fit)
    return result
