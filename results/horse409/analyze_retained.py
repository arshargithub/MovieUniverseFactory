"""Read-only retained-export measurements. No Blender or repair code invocation."""
from pathlib import Path
import json,hashlib
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from movie_factory.adapters.blender.nihang_repair363 import chest_delta
from movie_factory.adapters.blender.nihang_chest363 import fair_delta
R=Path(__file__).resolve().parents[2];O=R/'results/horse409'
A='.runtime/factory-native/sikh374-appearance-c124-inspect/horse-form374.npz';B='.runtime/factory-native/sikh386-appearance-c193-source/anatomy386-source.npz'
with np.load(R/A,allow_pickle=False) as z:a={k:z[k].copy() for k in z.files}
with np.load(R/B,allow_pickle=False) as z:b={k:z[k].copy() for k in z.files}
raw=a['mesh'];flat=a['shape'][0];w=a['weights'];gn=a['group_names'].tolist();e=a['edges'];faces=a['triangles']
def total(prefix):return w[:,[i for i,n in enumerate(gn) if any(n.startswith(p) for p in prefix)]].sum(1)
breast=total(['DEF-breast.']);limb=total(['DEF-upper_arm.','DEF-forearm.','DEF-shoulder.']);breast_chest=w[:,[gn.index(n) for n in ['DEF-breast.L','DEF-breast.R','DEF-chest']]].sum(1)
pre=(raw.astype(float)+chest_delta(raw,breast_chest)).astype(np.float32);post=(pre.astype(float)+fair_delta(pre,e,breast,limb)).astype(np.float32)
err=np.linalg.norm(post-flat,axis=1);c363=np.linalg.norm(pre-raw,axis=1);fair=np.linalg.norm(flat-pre,axis=1)
graph=coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(len(raw),len(raw))).tocsr();nc,labels=connected_components(graph);main=labels==np.bincount(labels).argmax()
roi=main&(np.abs(raw[:,0])<.36)&(raw[:,1]<-.18)&(raw[:,1]>-1.25)&(raw[:,2]>.95)&(raw[:,2]<1.8)
F=lambda f:b['source'][np.where(b['times']==f)[0][0]]
pose={f:F(f) for f in [283,315,333,339,346,367]}
angle=lambda v,u:float(np.degrees(np.arccos(np.clip(np.dot(v,u)/(np.linalg.norm(v)*np.linalg.norm(u)),-1,1))))
bones={}
for i,n in enumerate(b['bone_names'].tolist()):
 rows={f:b['bones'][np.where(b['times']==f)[0][0],i] for f in [283,333,339,346]}
 bones[n]=dict(angle333_to339_deg=angle(rows[333][1]-rows[333][0],rows[339][1]-rows[339][0]),head_displacement333_to339_m=float(np.linalg.norm(rows[333][0]-rows[339][0])),tail_displacement333_to339_m=float(np.linalg.norm(rows[333][1]-rows[339][1])),max_endpoint_drift_all183_from283_m=float(np.linalg.norm(b['bones'][:,i]-rows[283],axis=2).max()))
classes={}
for n,sel in [('breast_over_999',roi&(breast>.999)),('upperarm_over_999',roi&(total(['DEF-upper_arm.'])>.999)),('mixed_breast_arm',roi&(breast>.05)&(breast<.95)&(limb>.05)),('breast_majority',roi&(breast>.5))]:
 ids=np.flatnonzero(sel);d=np.linalg.norm(pose[339][ids]-pose[333][ids],axis=1)
 classes[n]=dict(count=len(ids),vertex_ids=ids.tolist(),mean_weight_breast=float(breast[ids].mean()) if len(ids) else None,mean333_to339_m=float(d.mean()) if len(ids) else None,max333_to339_m=float(d.max()) if len(ids) else None)
# Exact same new-source poses available for raw and flat geometries, not old326.
shape_effect={}
for f in [283,333,339,346,367]:
 d=np.linalg.norm(pose[f]-a['posed_'+str(f)],axis=1)
 shape_effect[str(f)]=dict(roi_max_m=float(d[roi].max()),roi_mean_m=float(d[roi].mean()),outside_changed_count=int((d[~roi]>1e-5).sum()))
# Largest differential breast/limb motion on actual connected edges (not stress).
within=roi[e[:,0]]&roi[e[:,1]];boundary=within&(np.abs(breast[e[:,0]]-breast[e[:,1]])>.2)
edgeids=np.flatnonzero(boundary);before=np.linalg.norm(pose[333][e[edgeids,0]]-pose[333][e[edgeids,1]],axis=1);after=np.linalg.norm(pose[339][e[edgeids,0]]-pose[339][e[edgeids,1]],axis=1);ratio=after/np.maximum(before,1e-9)
result=dict(scope='Retained actual exports; original/raw vs flat under same accepted80 poses. Requested old326/new339 factorial remains NOT_RUN without fresh native source.',sources={p:hashlib.sha256((R/p).read_bytes()).hexdigest() for p in [A,B]},reconstruction=dict(pre113_max_delta_from_raw_m=float(c363.max()),fairing113_max_delta_m=float(fair.max()),post113_replay_max_error_m=float(err.max()),replayed_vertices_over_1micrometre=int((err>1e-6).sum()),raw_equal=np.array_equal(raw,b['raw']),source193_is_raw=np.array_equal(b['rest'],b['raw']),weights_equal=np.array_equal(w,b['weights']),fairing_changed_vertices_over_1micrometre=int((fair>1e-6).sum())),coordinates='Horse object local; frozen root/world movement is deliberately excluded. Not world-forces or muscle simulation.',main_component_vertices=int(main.sum()),roi=dict(rule='Main skin, abs(x)<.36,-1.25<y<-.18,.95<z<1.8 in original rest local coordinates',vertices=int(roi.sum())),bone_response=bones,vertex_classes=classes,same_pose_shape_effect=shape_effect,connected_weight_boundary=dict(edges=len(edgeids),max_length_ratio333_to339=float(ratio.max()) if len(ratio) else None,min_length_ratio333_to339=float(ratio.min()) if len(ratio) else None),unknowns=['No matched old326 evaluated cage/segment export in retained files yet.','Raw donor is not exactly pre113: replay reconstructs pre113 but no native evaluation of it yet.','Group percentages and edge ratios alone do not establish visible fold location or a unique causal fix.','Bone static endpoints do not prove its entire skin deformation is rigid; actual vertex class response measured separately.'])
(O/'RETAINED_MEASUREMENTS.json').write_text(json.dumps(result,indent=2)+'\n');np.savez_compressed(O/'reconstructed_rest_controls.npz',raw=raw,pre113=pre,flat113=flat,post_replay=post,roi=roi)
brief={k:v for k,v in result.items() if k not in ['sources','vertex_classes']};brief['vertex_classes']={k:{j:u for j,u in v.items() if j!='vertex_ids'} for k,v in classes.items()};print(json.dumps(brief,indent=2))
