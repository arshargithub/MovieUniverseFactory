"""Read-only four-frame contact discriminator on qualified371source."""
import importlib.util,json
from pathlib import Path
import numpy as np
KIND='mounted_hand454_transition_inspect'
FRAMES=(318,319,320,321)

def validate(e):
    if e!={'kind':KIND,'target':'mounted leader'}:raise ValueError('TRANSITION454_SCOPE')
    return e

def load(name):
    s=importlib.util.spec_from_file_location('transition454_'+name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def run(bpy,out,e):
    validate(e);scene=load('nihang_support').select_production_scene(bpy)
    rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner']
    if rig.get('rein441_phase')!='transfer' or rig.get('right_support454')!=1:raise ValueError('TRANSITION454_SOURCE')
    saved=scene.frame_current
    if saved!=333:raise ValueError('TRANSITION454_SELECTED_FRAME')
    def capture():
        return {o.name:np.asarray([o.matrix_world[:]]+[p.matrix[:] for p in o.pose.bones],dtype=float) for o in (rig,horse)}|{pole.name:np.asarray([pole.matrix_world[:]],dtype=float)}
    before=capture();report=dict(frames=list(FRAMES),source_frame=saved,query=None,error=None,preservation={})
    try:report['query']=load('nihang_hand433').horse_clearance454(bpy,scene,FRAMES)
    except Exception as error:report['error']=type(error).__name__+': '+str(error);raise
    finally:
        scene.frame_set(saved);bpy.context.view_layer.update();after=capture()
        for name,expected in before.items():
            actual=after[name];cell=tuple(int(i) for i in np.unravel_index(np.abs(actual-expected).argmax(),actual.shape));report['preservation'][name]=dict(value=float(np.abs(actual-expected).max()),threshold=1e-5,frame=saved,entity=name,cell=cell,expected=float(expected[cell]),actual=float(actual[cell]),space='object/pose matrix entries')
        load('nihang_spear436').failure_tools().atomic_json(out/'transition454.json',report)
    if any(x['value']>x['threshold'] for x in report['preservation'].values()):raise ValueError('TRANSITION454_SOURCE_DRIFT')
    return dict(report='transition454.json',scope='Read-only transition geometry; no artist or directAVpass.')
