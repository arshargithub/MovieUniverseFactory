"""Read-only GLB skin/ownership preflight. No mesh editing/posing/rendering."""
import json,struct,hashlib
from pathlib import Path
import numpy as np
from movie_factory.adapters.blender.horse402 import SOURCE,SHA,validate_glb
p=Path(SOURCE);d=validate_glb(p);raw=p.read_bytes();n=struct.unpack_from('<I',raw,12)[0];offset=20+n;length,kind=struct.unpack_from('<II',raw,offset);assert kind==0x004e4942;buf=raw[offset+8:offset+8+length]
width={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16};dt={5121:'u1',5123:'<u2',5125:'<u4',5126:'<f4'}
def acc(i):
 a=d['accessors'][i];v=d['bufferViews'][a['bufferView']];assert 'sparse' not in a
 dtype=np.dtype(dt[a['componentType']]);w=width[a['type']]
 return np.ndarray((a['count'],w),dtype=dtype,buffer=buf,offset=v.get('byteOffset',0)+a.get('byteOffset',0),strides=(v.get('byteStride',w*dtype.itemsize),dtype.itemsize)).copy()
pr=d['meshes'][0]['primitives'][0];pos=acc(pr['attributes']['POSITION']);j=acc(pr['attributes']['JOINTS_0']);w=acc(pr['attributes']['WEIGHTS_0']);skin=d['skins'][0];assert len(pos)==len(w)==len(j)
names=[d['nodes'][i]['name'] for i in skin['joints']];parents={child:i for i,node in enumerate(d['nodes']) for child in node.get('children',[])}
weights={name:dict(vertex_influences=int(np.sum((j==k)&(w>0))),summed_weight=float(w[j==k].sum())) for k,name in enumerate(names)}
findings=['Foreleg clavicle chains are children of the joint named Bip01 Neck_01_19. Anatomical role must be inferred from native location/ownership; naive neck-to-neck name retarget would carry shoulders with cervical motion.','Single source action has no qualified rear. Do not adopt its stock timing as the reference-led action.','KHR_materials_unlit source uses baked-looking illumination; diffuse form proof needed before production coat material.','No anatomy or animation quality passes follow from these counts.']
out=dict(source=SOURCE,source_sha256=SHA,vertices=int(len(pos)),triangles=int(len(acc(pr['indices']))//3),finite_positions=bool(np.isfinite(pos).all()),finite_weights=bool(np.isfinite(w).all()),negative_weights=int(np.sum(w<0)),out_of_range_joint_indices=int(np.sum(j>=len(names))),weight_sum_min=float(w.sum(1).min()),weight_sum_max=float(w.sum(1).max()),unweighted_vertices=int(np.sum(w.sum(1)==0)),joint_parentage={d['nodes'][i]['name']:d['nodes'][parents[i]]['name'] if i in parents else None for i in skin['joints']},weight_ownership=weights,findings=findings,status='READ_ONLY_PREFLIGHT; native rest/pose/AV NOT_RUN')
Path('results/horse402/SOURCE_SKIN_AUDIT.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ['joint_parentage','weight_ownership']},indent=2))
