"""Record source/transport only, never a generic artistic positive."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/grip476-moving';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);B=Bridge(C);name=sys.argv[1];run=B.runs(s)[name];assert run['status']=='RETURNED';assert not pk.read_json(R,run['artifacts']['scripts']['path']).get('known_source_defects')
operation=next(x for x in s['brief']['production_contract397']['operations'] if x['id']==name)
if set(operation['produces'])!={'transport'}:
 raise ValueError('GENERIC_TRANSPORT_MUST_NOT_CONSUME_TYPED_PROOF_REVIEW')
note='Actual returned source/output bindings verified; transport only, not anatomical credibility, motion or AVapproval.'
if name=='inspectField':
 from movie_factory.adapters.blender import nihang_grip475_field as field
 folder=Path(run['artifacts']['native']['path']).parent;x=pk.read_json(R,str(folder/'field475.json'));assert x['numeric_admissible'] is True;assert len(x['records'])==140 and [r['frame'] for r in x['records']]==list(range(252,392));assert x['max_lift']<=.04 and x['max_wrist_degrees']<=1.05*180/3.141592653589793 and x['max_forearm_correction']<=110;assert x['packed_numeric_bytes']<=256000
 diag=pk.read_json(R,run['artifacts']['scripts']['path']);texts=diag.get('embedded_texts',[]);row=next(t for t in texts if t['name']==field.TEXT);assert not row['use_module'];data=field.unpack_field(row['body']);assert data['source_sha']==field.SOURCE_SHA and data['numeric_admissible'] is True
 note+=' Actual140-frame inert field is numerically admissible and its exact bounded float32payload decodes; original Text guard unchanged. This supplies no art or moving qualification.'
if name=='transferField':
 folder=Path(run['artifacts']['native']['path']).parent;x=pk.read_json(R,str(folder/'field475.json'));cloth=pk.read_json(R,str(folder/'field475-cloth.json'));assert x['phase']=='transfer' and len(x['contacts'])==140;assert all(v['value']<=v['threshold'] for v in x['guard'].values());assert all(v['value']<=v['threshold'] for v in x['quality'].values());assert all(cloth['values'][k]==0 for k in ['flag_actor','flag_horse','flag_pole','new_cache']);assert cloth['values']['pins']<=.006 and cloth['values']['stretch']<=1.7
 note+=' Actual140-frame pose/frozen/horse/rein/length/pole and hand-shaft/horse/ground/thumb-up/index-side vetoes pass. Original tied flag has current pole provenance and passes pin/stretch and actor preservation. Actual moving appearance remains unqualified.'
if name in ['static475','thumb']:
 p=Path(run['artifacts']['native']['path']).parent/('thumb477.json' if name=='thumb' else 'grip475.json');x=pk.read_json(R,str(p));assert all(v['value']<=v['threshold'] for v in x['guard'].values());assert all(x['quality'][k]<=v for k,v in x['quality_thresholds'].items());note+=' Actual frozen/source/length/source and actual distal cylinder-skin metrics pass their limited numerical thresholds. Images retain veto.'
v=dict(verdict='PASS',observation=note,comparison='Actual returned source/guard checks only.',open_defects=[],evidence=run['artifacts'],run_digest=pk.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation=note),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']});B.record_review(T,name,v);(D/f'c{s["cycle"]}-{name}-transport.json').write_text(json.dumps(v,indent=2)+'\n');print(name,'transport recorded; art remains unqualified')
