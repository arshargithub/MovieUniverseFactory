"""Actual624owner and native-frame inventory; transport is not art acceptance."""
import json
from pathlib import Path
from movie_factory import production_knowledge as p,quality_readiness511 as q
R=Path.cwd();D=R/'results/head529';O=D/'review625';O.mkdir(exist_ok=True)
bind=lambda x:dict(path=str(x.relative_to(R)),sha256=p.file_hash(x))
def save(n,v):
 f=O/n;t=json.dumps(v,indent=2)+'\n'
 if f.exists():assert f.read_text()==t,('IMMUTABLE',n)
 else:f.write_text(t)
 return bind(f)
b=json.loads((D/'c625/brief.json').read_text());native=R/'.runtime/factory-native/head529-c624-headAlign/scene.blend';media=json.loads((D/'MEDIA625.json').read_text())
candidate=dict(id='head529-aligned624-review625',artifacts=dict(retained_native=bind(native),read_only_native625=bind(R/'.runtime/factory-native/head529-c625-sourceRead/scene.blend'),**media['clips']),scope='Head facing before hoist, with protected accepted grip/drop/rearing. Unaccepted current derivative; no whole-leader or full-speed acceptance.')
save('candidate.json',candidate)
before=json.loads((native.parent/'before-owners529.json').read_text());after=json.loads((native.parent/'after-owners529.json').read_text());owners=sorted(x for r in b['quality511']['regions'] for x in r['entities']);assert sorted(before)==sorted(after)==owners
bb=save('before-owners.json',before);aa=save('after-owners.json',after)
wb=save('change-witness.json',dict(source=b['quality511']['source'],native=bind(native),before=bb,after=aa,actual_captures=[bind(native.parent/'before-owners529.json'),bind(native.parent/'after-owners529.json')],scope='Actual source616/current624at276; body includes head pose and17head accessory transforms.140frame guards separately cover exact non-head poses, hand/shaft/horse and measured skin coupling.'))
entities=[dict(id=x,changed=p.digest(before[x])!=p.digest(after[x]),witness=wb) for x in owners]
assert [x['id'] for x in entities if x['changed']]==['MF coherent Nihang body'],entities
cb=save('changes.json',dict(source=b['quality511']['source'],native=bind(native),candidate_digest=p.digest(candidate),entities=entities))
expected={p.digest(c):c for criterion in b['diagnostic_package528']['criteria'] for rows in b['quality511']['evidence_conditions'][criterion].values() for c in rows};samples={}
# Dense evidence is preferred over duplicate early frames; front remains early-only.
for name in ['dense0','dense1','revDense0','revDense1','front']+[f'portrait{i}' for i in range(5)]:
 run=json.loads((D/f'c625/{name}-run.json').read_text());folder=R/f'.runtime/factory-native/head529-c625-{name}';assert run['status']=='RETURNED'
 for row in json.loads((folder/'frames.json').read_text()):
  for key,profile in expected.items():
   if row['frame']!=profile['frame'] or row['view']!=profile['view'] or key in samples:continue
   image=bind(folder/row['file']);assert image['sha256']==row['sha256']
   sample=dict(id='s'+key[:16],conditions=profile,image=image,native=run['parent'],frame_manifest=bind(folder/'frames.json'),job=bind(folder/'job.json'));assert sample['native']==candidate['artifacts']['read_only_native625'];q.verify_sample(R,sample,profile);samples[key]=sample
assert set(samples)==set(expected),('MISSING',[expected[k] for k in set(expected)-set(samples)])
ib=save('native-evidence-inventory.json',dict(candidate_digest=p.digest(candidate),samples=list(samples.values()),scope='Actual native job/selector/frame/profile provenance only.'))
report=dict(contract_digest=p.digest(b['quality511']),changes=cb,evidence_inventory=ib);_,_,affected,_=q.inventory(R,b,candidate,report)
save('inventory-report.json',dict(**report,affected_regions=sorted(affected),profile_count=len(samples),artistic_acceptance=False));print('Actual5owner inventory;',len(samples),'profiles; affected',sorted(affected))
