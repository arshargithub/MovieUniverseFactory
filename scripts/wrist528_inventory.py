"""Actual source/readback/frame inventory for the unaccepted528review package."""
import json
from pathlib import Path
from movie_factory import production_knowledge as p,quality_readiness511 as q
R=Path.cwd();D=R/'results/wrist528';O=D/'review619';O.mkdir(exist_ok=True)
bind=lambda x:dict(path=str(x.relative_to(R)),sha256=p.file_hash(x))
def save(name,value):
 f=O/name;t=json.dumps(value,indent=2)+'\n'
 if f.exists():assert f.read_text()==t,('IMMUTABLE_EVIDENCE',name)
 else:f.write_text(t)
 return bind(f)
b=json.loads((D/'brief619.json').read_text())
paths={'retained_native':'.runtime/factory-native/wrist528-c616-boundaryOwner/scene.blend','read_only_native617':'.runtime/factory-native/wrist528-c617-sourceRead/scene.blend','read_only_native618':'.runtime/factory-native/wrist528-c618-qualityAfter/scene.blend',
 'read_only_native619':'.runtime/factory-native/wrist528-c619-sourceRead/scene.blend','comparison':'results/wrist528/media617/pair-review-v2.mp4','revealing':'results/wrist528/media617/reverse-review-v2.mp4','context':'results/wrist528/media618/portrait-review.mp4'}
candidate=dict(id='wrist528-initial-drop616-review619',artifacts={k:bind(R/v) for k,v in paths.items()},scope='Wrist/initial side drop276..301and real continuity handles; unaccepted read-only aliases explicitly included, not new artistic masters.')
save('candidate.json',candidate)
before=json.loads((R/'.runtime/factory-native/wrist528-c618-qualityBefore/quality528.json').read_text());after=json.loads((R/'.runtime/factory-native/wrist528-c618-qualityAfter/quality528.json').read_text())
for item,source in [(before,b['quality511']['source']),(after,candidate['artifacts']['read_only_native617'])]:
 assert (R/item['source']['path']).resolve()==(R/source['path']).resolve() and item['source']['sha256']==source['sha256'] and item['frame']==276
owners=sorted(x for r in b['quality511']['regions'] for x in r['entities']);assert sorted(before['owners'])==sorted(after['owners'])==owners
bb=save('before-owners.json',before['owners']);aa=save('after-owners.json',after['owners'])
wb=save('change-witness.json',dict(source=b['quality511']['source'],native=candidate['artifacts']['read_only_native617'],before=bb,after=aa,actual_captures=[bind(R/'.runtime/factory-native/wrist528-c618-qualityBefore/quality528.json'),bind(R/'.runtime/factory-native/wrist528-c618-qualityAfter/quality528.json')],scope='Actual source571/current617geometry/pose at276. Frozen horse uses existing six-decimal worker snapshot precision;616independently verifies140frames.'))
entities=[dict(id=x,changed=p.digest(before['owners'][x])!=p.digest(after['owners'][x]),witness=wb) for x in owners]
assert not next(x['changed'] for x in entities if x['id']=='horse.rig')
cb=save('changes.json',dict(source=b['quality511']['source'],native=candidate['artifacts']['read_only_native617'],candidate_digest=p.digest(candidate),entities=entities))
expected={p.digest(c):c for criterion in b['diagnostic_package528']['criteria'] for rows in b['quality511']['evidence_conditions'][criterion].values() for c in rows};samples={}
jobs=[(617,n) for n in ['reverse0','reverse1','palmar','dorsal','axial','shotMedium']]+[(618,f'portrait{i}') for i in range(5)]+[(619,'exactReference')]
for cycle,name in jobs:
 run=json.loads((D/f'{cycle}-{name}-run.json').read_text());folder=R/f'.runtime/factory-native/wrist528-c{cycle}-{name}';assert run['status']=='RETURNED'
 for row in json.loads((folder/'frames.json').read_text()):
  for key,profile in expected.items():
   if row['frame']!=profile['frame'] or row['view']!=profile['view']:continue
   image=bind(folder/row['file']);assert image['sha256']==row['sha256'];assert key not in samples,('DUPLICATE_PROFILE',profile)
   sample=dict(id='s'+key[:16],conditions=profile,image=image,native=run['parent'],frame_manifest=bind(folder/'frames.json'),job=bind(folder/'job.json'))
   assert sample['native'] in candidate['artifacts'].values();q.verify_sample(R,sample,profile);samples[key]=sample
assert set(samples)==set(expected),('MISSING_PROFILES',[expected[k] for k in set(expected)-set(samples)])
ib=save('native-evidence-inventory.json',dict(candidate_digest=p.digest(candidate),samples=list(samples.values()),scope='Actual profile/sample/frame/job checks, not visibility or anatomy judgment.'))
report=dict(contract_digest=p.digest(b['quality511']),changes=cb,evidence_inventory=ib)
_,_,affected,_=q.inventory(R,b,candidate,report)
save('inventory-report.json',dict(**report,affected_regions=sorted(affected),profile_count=len(samples),source_readback_scope='276only;140frameguard616separately retained.',artistic_acceptance=False))
print('Actual five-entity inventory,',len(samples),'native evidence profiles; affected:',sorted(affected))
