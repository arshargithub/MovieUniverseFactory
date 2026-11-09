"""Actual affected-frame owner change and current native-image inventory."""
import json,sys
from pathlib import Path
from movie_factory import production_knowledge as p,quality_readiness511 as quality
N=int(sys.argv[1]) if len(sys.argv)>1 else 639
assert N in {638,639}
R=Path.cwd();D=R/'results/hoist530';O=D/f'review{N}';O.mkdir(exist_ok=True)
bind=lambda q:dict(path=str(q.relative_to(R)),sha256=p.file_hash(q))
def save(name,v):
 q=O/name;t=json.dumps(v,indent=2)+'\n'
 if q.exists():assert q.read_text()==t,('IMMUTABLE',name)
 else:q.write_text(t)
 return bind(q)
b=p.read_json(R,f'results/hoist530/c{N}/brief.json');media=p.read_json(R,f'results/hoist530/MEDIA{N}.json')
candidate=dict(id=f'hoist530-current-flag637-evidence{N}',artifacts=dict(retained_native=media['native'],read_only_native638=media['read_only_alias'],arm_motion=media['arm_native'],**media['clips']),scope='Unaccepted reference-led hoist and current physical flag, protected accepted grip/drop/head/horse. Clear moving reverse view supplements the unchanged film camera; pending Director review, no whole-character or production acceptance.')
if N==639:candidate['artifacts']['read_only_native639']=media['arm_native']
save('candidate.json',candidate)
paths={side:R/f'.runtime/factory-native/hoist530-c638-owners{side}/owners530.json' for side in ['Before','After']};readbacks={k:json.loads(v.read_text()) for k,v in paths.items()}
assert all(v['source_unchanged'] and v['frame']==330 for v in readbacks.values())
def same_source(actual,expected):
 return actual['sha256']==expected['sha256'] and (R/actual['path']).resolve()==(R/expected['path']).resolve()
assert same_source(readbacks['Before']['source'],b['quality511']['source'])
assert same_source(readbacks['After']['source'],candidate['artifacts']['retained_native'])
before=readbacks['Before']['owners'];after=readbacks['After']['owners'];owners=sorted(x for r in b['quality511']['regions'] for x in r['entities']);assert sorted(before)==sorted(after)==owners
bb=save('before-owners.json',before);aa=save('after-owners.json',after)
witness=save('change-witness.json',dict(source=b['quality511']['source'],native=candidate['artifacts']['retained_native'],before=bb,after=aa,frame=330,actual_captures=[bind(paths['Before']),bind(paths['After'])],guard=bind(R/'.runtime/factory-native/hoist530-c637-flag/flag530.json'),scope='Actual seven-owner330before/current captures. Includes new cloth and spearhead; does not infer edited330state from settled391. Original624baseline retained,637actor preservation separately covers140frames.'))
entities=[dict(id=k,changed=p.digest(before[k])!=p.digest(after[k]),witness=witness) for k in owners]
assert next(x['changed'] for x in entities if x['id']=='horse.rig') is False,'FROZEN_HORSE_CHANGED'
changes=save('changes.json',dict(source=b['quality511']['source'],native=candidate['artifacts']['retained_native'],candidate_digest=p.digest(candidate),entities=entities))
expected={p.digest(c):c for crit in b['diagnostic_package528']['criteria'] for rows in b['quality511']['evidence_conditions'][crit].values() for c in rows};samples={}
jobs=[(638,name) for name in [f'film{i}' for i in range(7)]+['intended','flagFront','flagReverse','armSide','palmar','dorsal']]+([(639,f'reverse{i}') for i in range(5)] if N==639 else [])
for cycle,name in jobs:
 run=p.read_json(R,f'results/hoist530/c{cycle}/{name}-run.json');assert run['status']=='RETURNED';folder=R/f'.runtime/factory-native/hoist530-c{cycle}-{name}'
 for row in json.loads((folder/'frames.json').read_text()):
  for key,profile in expected.items():
   if key in samples or row['frame']!=profile['frame'] or row['view']!=profile['view']:continue
   image=bind(folder/row['file']);assert image['sha256']==row['sha256'];sample=dict(id='s'+key[:16],conditions=profile,image=image,native=run['parent'],frame_manifest=bind(folder/'frames.json'),job=bind(folder/'job.json'));assert sample['native'] in candidate['artifacts'].values();quality.verify_sample(R,sample,profile);samples[key]=sample
assert set(samples)==set(expected),('MISSING',[expected[k] for k in set(expected)-set(samples)])
inventory=save('native-evidence-inventory.json',dict(candidate_digest=p.digest(candidate),samples=list(samples.values()),scope='Actual decoded source/job/frame/view/profile provenance. Visibility, anatomy, cloth quality and motion remain actual review judgments.'))
report=dict(contract_digest=p.digest(b['quality511']),changes=changes,evidence_inventory=inventory);_,_,affected,_=quality.inventory(R,b,candidate,report)
save('inventory-report.json',dict(**report,affected_regions=sorted(affected),profile_count=len(samples),artistic_acceptance=False));print('Actual330seven-owner inventory;',len(samples),'matched current profiles; affected',sorted(affected))
