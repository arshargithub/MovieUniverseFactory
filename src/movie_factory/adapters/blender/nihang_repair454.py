"""One fixed earlier-support integration on exact qualified370static source."""
import importlib.util
from pathlib import Path
KIND='mounted_rein_transition454_repair'
SOURCE_SHA='05a1b30e2814aab0ca3d5036ffa2b019fe54b4e22a9e1496c696bcf72739b238'
SOURCE_GUARD='REIN454_REPAIR_SOURCE'
SOURCE_DEFINITION={'source_valid':0}
DELTA=[-.11,0,.025]
QUERY_FRAMES=tuple(range(301,353))

def validate(e):
    if e!={'kind':KIND,'target':'mounted leader'}:raise ValueError('REPAIR454_SCOPE')
    return e

def weight(frame,start):
    if frame<=start or frame>=350:return 0.
    t=(frame-start)/(333-start) if frame<=333 else (350-frame)/17
    return t*t*t*(10+t*(-15+6*t))

def difference(frame):return weight(frame,303)-weight(frame,314)

def load(name):
    s=importlib.util.spec_from_file_location('repair454_'+name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def run(bpy,out,e):
    validate(e);failure=load('nihang_spear436').failure_tools();context=failure.native_context(out,__file__);actual=context['source']['sha256'];bad=int(actual!=SOURCE_SHA)
    failure.write_guard(out,context,SOURCE_GUARD,'before_repair',dict(source_valid=dict(value=bad,threshold=0,frame=333,entity='exact370supported static source',expected=SOURCE_SHA,actual=actual,space='SHA256')))
    if bad:raise ValueError('REPAIR454_WRONG_SOURCE')
    rig=bpy.data.objects['MF coherent Nihang rig']
    if rig.get('right_transition454'):raise ValueError('REPAIR454_REAPPLY')
    support=load('nihang_support454');support._run(bpy,out,dict(kind=support.KIND,target='mounted leader',delta=DELTA),weight_fn=difference,allow_supported=True)
    transfer=load('nihang_rein441');transfer.run(bpy,out,dict(kind=transfer.KIND,target='mounted leader',phase='transfer',angles=[[1.15,1.25,.65],[1.2,1.3,.7],[1.2,1.3,.7],[1.15,1.2,.65]],thumb=[[.55,.75,.37],[0,.65,.76],[-.45,.85,-.25]],adduction=1.))
    scene=load('nihang_support').select_production_scene(bpy);query=None;error=None
    try:query=load('nihang_hand433').horse_clearance454(bpy,scene,QUERY_FRAMES)
    except Exception as problem:error=type(problem).__name__+': '+str(problem);raise
    finally:
        scene.frame_set(333);bpy.context.view_layer.update();failure.atomic_json(out/'repair454.json',dict(context=context,source=SOURCE_SHA,recipe=e,delta=DELTA,old_window=[314,333,350],new_window=[303,333,350],correction_is_difference=True,query=query,error=error,scope='One earlier-supported source integration.333form fixed; contact/art/AVrequire actual review, no automatic pass.'))
    rig['right_transition454']=1
    return dict(report='repair454.json',scope='One finite375correction; source-form/geometry/poses and DirectorAVstill separate.')
