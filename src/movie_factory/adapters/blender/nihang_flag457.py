"""Rebuild inherited455flag against qualified457pole, under original solver limits."""
import importlib.util,json,hashlib,re
from pathlib import Path
import numpy as np
KIND='mounted_flag457_refresh'
OLD='a897bbe8b3b12087e1168f3f494a8a9e7e825c589b2db7a66f34d373b6987b33'
OLD463='f80e741ca44908aa7fcd17ced01a1e3e6890cf8138ccd54fc9c8bcb56f4866d2'
SOURCE463_SHA='dbdddb7ffb55119b122c5b7531be65dcb2407a0b292ab8e5862469e8aca3c8d3'
SOURCE_GUARD='FLAG457_SOURCE';SOURCE_DEFINITION={'source_valid':0}
GUARD='FLAG457_PRESERVATION';DEFINITION=dict(actor=0,horse=0,pole=0,new_cache=0,pins=.006,stretch=1.7)

def validate(e):
    if e!={'kind':KIND,'target':'mounted leader'}:raise ValueError('FLAG457_SCOPE')
    return e

def load(name):
    s=importlib.util.spec_from_file_location('flag457_'+name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def tie_names(rows):
    """Resolve exactly three owned ties, including Blender datablock suffixes."""
    found={}
    for row in rows:
        match=re.fullmatch(r'363 pole tie ([012])(?:\.\d{3})?',row['name'])
        if not match or row['type']!='CURVE' or row['parent']!='LEADER spear world contact owner':
            raise ValueError('FLAG457_TIE_OWNERSHIP')
        index=int(match[1])
        if index in found:raise ValueError('FLAG457_TIE_DUPLICATE')
        found[index]=row['name']
    if set(found)!={0,1,2}:raise ValueError('FLAG457_TIE_COVERAGE')
    return [found[i] for i in range(3)]

def source_valid(rig, old, scene, flag_present):
    common=rig.get('lift457_phase')=='transfer' and scene.get('flag363')==1 and flag_present
    legacy=not scene.get('flag457_refreshed') and old.get('pole_matrix_sha256')==OLD
    current=(rig.get('arms463_phase')=='transfer' and rig.get('arms463_source')==SOURCE463_SHA
             and scene.get('flag457_refreshed')==1 and not scene.get('flag463_refreshed')
             and old.get('pole_matrix_sha256')==OLD463)
    return bool(common and (legacy or current))

def solver_end(rig):
    #463 prepared motion ends391: one full second beyond the367picture out.
    #Do not simulate the unrelated inherited continuation beginning392.
    return 391 if (rig.get('arms463_phase')=='transfer' and
                   rig.get('arms463_source')==SOURCE463_SHA) else 418


def run(bpy,out,e):
    validate(e);fail=load('nihang_spear436').failure_tools();ctx=fail.native_context(out,__file__);scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];name='MF363 physically solved tied pennant';text=bpy.data.texts.get('MF363 cloth provenance DATA.json');old=json.loads(text.as_string()) if text else {};ok=source_valid(rig,old,scene,name in scene.objects)
    rows=[dict(name=o.name,type=o.type,parent=o.parent.name if o.parent else None) for o in scene.objects if o.name.startswith('363 pole tie ')]
    tie_error=None
    try:ties=tie_names(rows)
    except ValueError as error:ties=[];tie_error=str(error)
    ok=ok and tie_error is None
    fail.write_guard(out,ctx,SOURCE_GUARD,'before_invalidation',dict(source_valid=dict(value=int(not ok),threshold=0,frame=333,entity='qualified457lift + inherited455cache and three owned ties',expected=[OLD,OLD463],actual=dict(pole_digest=old.get('pole_matrix_sha256'),ties=rows,tie_error=tie_error),space='source/phase contract; Bridge pose_form required')))
    if not ok:raise ValueError('FLAG457_SOURCE')
    sig=lambda ob:hashlib.sha256(np.asarray([ob.matrix_world[:]]+[p.matrix[:] for p in ob.pose.bones],dtype='<f4').tobytes()).hexdigest()
    before={};mats=[];end=solver_end(rig)
    for f in range(230,end+1):
        scene.frame_set(max(252,f));bpy.context.view_layer.update();mats.append([list(r) for r in pole.matrix_world])
        if 252<=f<=391:before[f]=(sig(rig),sig(horse),np.asarray(pole.matrix_world,dtype='<f4').tobytes())
    current=hashlib.sha256(np.asarray(mats,dtype='<f8').tobytes()).hexdigest()
    if current==OLD:raise ValueError('FLAG457_INPUT_NOT_CHANGED')
    removed=[]
    for n in [name,*ties]:
        ob=bpy.data.objects.get(n)
        if ob is None or ob not in list(scene.objects):raise ValueError('FLAG457_EXPECTED_OBJECT:'+n)
        removed.append(dict(name=n,type=ob.type,parent=ob.parent.name if ob.parent else None));bpy.data.objects.remove(ob,do_unlink=True)
    text.name='MF457 retained previous455cloth provenance DATA.json';scene['flag363']=0
    fail.atomic_json(out/'flag457-invalidation.json',dict(context=ctx,old=old,current_digest=current,removed=removed,source_preserved=ctx['source']))
    result=load('nihang_flag363').run(bpy,out,final_frame=end);new=json.loads(bpy.data.texts['MF363 cloth provenance DATA.json'].as_string());worst=dict(actor=0,horse=0,pole=0,new_cache=int(new['pole_matrix_sha256']!=current or new['frames']!=[230,end] or new.get('input_source_frames')!=[252,end]),pins=max(r['pin_error'] for r in result['records']),stretch=max(r['maximum_edge_stretch'] for r in result['records']))
    for f,rows in before.items():
        scene.frame_set(f);bpy.context.view_layer.update();worst['actor']=max(worst['actor'],int(sig(rig)!=rows[0]));worst['horse']=max(worst['horse'],int(sig(horse)!=rows[1]));worst['pole']=max(worst['pole'],int(np.asarray(pole.matrix_world,dtype='<f4').tobytes()!=rows[2]))
    values={k:dict(value=v,threshold=DEFINITION[k],frame=333,entity='current457pole/cloth and frozen actors',expected='Exact signatures/cache and original363pin/stretch limits',actual=v,space='signatures,metres,length ratio') for k,v in worst.items()};fail.write_guard(out,ctx,GUARD,'post_rebake',values)
    if any(v['value']>v['threshold'] for v in values.values()):raise ValueError('FLAG457_GUARD')
    scene['flag457_refreshed']=1
    if rig.get('arms463_phase')=='transfer':scene['flag463_refreshed']=1;scene['flag463_valid_end']=end
    scene.frame_set(333);bpy.context.view_layer.update();fail.atomic_json(out/'flag457.json',dict(context=ctx,metrics=values,old_provenance=old,new_provenance=new,scope='Current-input solver and original limits only; visual cloth/face-clearance and AV require review.'))
    return dict(report='flag457.json')
