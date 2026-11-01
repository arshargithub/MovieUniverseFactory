"""Explicit invalidation/rebake of known stale363flag against455final pole clock."""
import hashlib,json,importlib.util
from pathlib import Path
import numpy as np
KIND='mounted_flag455_refresh'
SOURCE_GUARD='FLAG455_KNOWN_STALE_SOURCE'
SOURCE_DEFINITION={'source_valid':0}
GUARD='FLAG455_REFRESH_PRESERVATION'
DEFINITION={'actor':0,'horse':0,'pole':0,'new_cache':0,'pins':.006,'stretch':1.7}
OLD='a93a49fa72941c08ed6091df8b69b7a98487a07bbe38a9191690f43cdbccea80'

def validate(e):
 if e!={'kind':KIND,'target':'mounted leader'}:raise ValueError('FLAG455_SCOPE')
 return e

def load(name):
 s=importlib.util.spec_from_file_location('flag455_'+name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def run(bpy,out,e):
 validate(e);failure=load('nihang_spear436').failure_tools();context=failure.native_context(out,__file__);scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];name='MF363 physically solved tied pennant';text=bpy.data.texts.get('MF363 cloth provenance DATA.json');old=json.loads(text.as_string()) if text else {};good=(rig.get('spear455_phase')=='transfer' and old.get('pole_matrix_sha256')==OLD and scene.get('flag363')==1 and name in scene.objects and not scene.get('flag455_refreshed'))
 failure.write_guard(out,context,SOURCE_GUARD,'before_invalidation',dict(source_valid=dict(value=int(not good),threshold=0,frame=333,entity='qualified455transfer + known363stale input',expected=OLD,actual=old.get('pole_matrix_sha256'),space='source markers and provenance; Bridge pose_form required')))
 if not good:raise ValueError('FLAG455_SOURCE')
 def sig(o):return hashlib.sha256(np.asarray([o.matrix_world[:]]+[p.matrix[:] for p in o.pose.bones],dtype='<f4').tobytes()).hexdigest()
 before={};mats=[]
 for f in range(230,419):
  scene.frame_set(max(252,f));bpy.context.view_layer.update();mats.append([list(r) for r in pole.matrix_world])
  if f>=252 and f<=391:before[f]=(sig(rig),sig(horse),np.asarray(pole.matrix_world,dtype='<f4').tobytes())
 current=hashlib.sha256(np.asarray(mats,dtype='<f8').tobytes()).hexdigest()
 if current==OLD:raise ValueError('FLAG455_SOURCE_NOT_STALE')
 removed=[]
 for n in [name,*['363 pole tie '+str(i) for i in range(3)]]:
  ob=bpy.data.objects.get(n)
  if ob is None or ob not in list(scene.objects):raise ValueError('FLAG455_EXPECTED_OBJECT:'+n)
  removed.append(dict(name=n,type=ob.type,parent=ob.parent.name if ob.parent else None));bpy.data.objects.remove(ob,do_unlink=True)
 text.name='MF455 retained stale363cloth provenance DATA.json';scene['flag363']=0
 failure.atomic_json(out/'flag455-invalidation.json',dict(context=context,old_provenance=old,old_digest=OLD,current_digest=current,removed=removed,source_preserved=context['source'],scope='Explicit invalidation only in derivative; original native/cache retained.'))
 result=load('nihang_flag363').run(bpy,out);new=json.loads(bpy.data.texts['MF363 cloth provenance DATA.json'].as_string());worst=dict(actor=0,horse=0,pole=0,new_cache=int(new['pole_matrix_sha256']!=current),pins=max(r['pin_error'] for r in result['records']),stretch=max(r['maximum_edge_stretch'] for r in result['records']))
 for f,rows in before.items():
  scene.frame_set(f);bpy.context.view_layer.update();worst['actor']=max(worst['actor'],int(sig(rig)!=rows[0]));worst['horse']=max(worst['horse'],int(sig(horse)!=rows[1]));worst['pole']=max(worst['pole'],int(np.asarray(pole.matrix_world,dtype='<f4').tobytes()!=rows[2]))
 metrics={k:dict(value=v,threshold=DEFINITION[k],frame=333,entity='current pole/flag cache and protected actors',expected='Exact actor/horse/pole/cache inputs; original363pin/stretch limits',actual=v,space='exact signatures;meters;edge length ratio') for k,v in worst.items()};failure.write_guard(out,context,GUARD,'after_rebake',metrics)
 if any(v['value']>v['threshold'] for v in metrics.values()):raise ValueError('FLAG455_REFRESH_GUARD')
 scene['flag455_refreshed']=1;scene.frame_set(333);bpy.context.view_layer.update();failure.atomic_json(out/'flag455.json',dict(context=context,metrics=metrics,old_provenance=old,new_provenance=new,scope='Actual current-input rebake and technical guards; cloth silhouette/face-clearance/AVstill require review.'));return dict(report='flag455.json')
