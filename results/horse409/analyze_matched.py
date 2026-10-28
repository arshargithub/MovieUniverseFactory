"""Read-only analysis of the completed fixed four-cell experiment."""
from pathlib import Path
import numpy as np,json,hashlib
R=Path(__file__).resolve().parents[2];O=R/'results/horse409';native=R/'.runtime/factory-native'
def read(source):
 p=native/('horse409-owner-'+source)
 with np.load(p/'causal409.npz',allow_pickle=False) as z:a={k:z[k].copy() for k in z.files}
 return a,json.loads((p/'causal409.json').read_text())
a,ar=read('old_export');b,br=read('new_export')
changed=np.linalg.norm(a['pre113'][0]-a['flat113'][0],axis=1)>1e-6
checks={k:np.array_equal(a[k],b[k]) for k in ['pre113','flat113','weights','group_names','rest_matrices','triangles','edges']}
checks.update(paired_rig_invariant=ar['shape_change_rig_matrix_error']==br['shape_change_rig_matrix_error']==0,restored=ar['source_shapes_weights_restored'] and br['source_shapes_weights_restored'])
assert all(checks.values())
ret=np.load(native/'sikh374-appearance-c124-inspect/horse-form374.npz');checks['new339_matches_retained_exactly']=np.array_equal(b['flat113_posed'],ret['posed_339'])
metrics={}
for label,z in [('old326',a),('new339',b)]:
 d=np.linalg.norm(z['flat113_posed']-z['pre113_posed'],axis=1)
 metrics[label]=dict(fairing_posed_max_m=float(d.max()),fairing_posed_mean_changed_vertices_m=float(d[changed].mean()),outside_changed_set_max_m=float(d[~changed].max()))
record=dict(scope='Completed exact pre113/flat113 by old326/new339 experiment. Diagnostic only; no repaired horse or production acceptance.',invariants=checks,changed_vertices_over_1micrometre=int(changed.sum()),rest_fairing_max_m=float(np.linalg.norm(a['pre113'][0]-a['flat113'][0],axis=1).max()),metrics=metrics,shape_pose_interaction_max_m=float(np.linalg.norm((b['flat113_posed']-b['pre113_posed'])-(a['flat113_posed']-a['pre113_posed']),axis=1).max()),shape_values={n:r['cells'] for n,r in [('old326',ar),('new339',br)]},driver_state={},observations=['Lower-chest overhang is visible before113 under old326, not solely introduced by the three later micro-motion units.','Fairing113 removes anterior/inferior bulk but leaves a ledge at the chest/foreleg junction at old326 and new339.','New339 changes the neck/forelimb relationship and exposes the sharper underside; shape-only fairing does not eliminate it.'],limits=['Two representative descent poses, not an exhaustive sweep or calibrated perceptual severity ranking.','Restored pre113 is actual110 after earlier106 correction; it is not the untouched raw donor.','Skin weights and segmented rig response explain a supported mechanism; no independent bone/weight ablation was authorized, so a uniquely sufficient repair is not proved.','Scientific indexed-cage views omit subdivision and production lighting; existing native shot evidence supplies visual manifestation.'])
for label,base in [('old326','old_export'),('new339','new_export')]:
 d=json.loads((native/('horse409-owner-'+base)/'script-diagnostics.json').read_text());record['driver_state'][label]=dict(drivers=len(d['drivers']),invalid=sum(not x['valid'] for x in d['drivers']),known_source_defects=d['known_source_defects'],embedded_scripts_executed=False)
(O/'MATCHED_MEASUREMENTS.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({k:v for k,v in record.items() if k not in ['shape_values','limits']},indent=2))
