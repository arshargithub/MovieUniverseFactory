"""Additional actual mesh/checkpoint checks, then ordinary transport-only review."""
import json,runpy,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state('sikh335-supporting-appearance');step=sys.argv[1]
if step=='gripTarget':
 run=Bridge(C).runs(s)[step];assert run['status']=='RETURNED';folder=R/Path(run['artifacts']['native']['path']).parent;x=json.loads((folder/'power482.json').read_text())
 assert all(v['value']<=v['threshold'] for v in x['guard'].values()),'ACTUAL_PRESERVATION_FAILED'
 assert all(x['quality'][k]<=v for k,v in x['quality_thresholds'].items()),'ACTUAL_CONTACT_FAILED'
 cp=x['fit_checkpoint'];assert cp['path']=='fit-checkpoint482.json' and pk.file_hash(folder/cp['path'])==cp['sha256'],'CHECKPOINT_NOT_VERIFIED'
 checkpoint=json.loads((folder/cp['path']).read_text());assert checkpoint['phase']=='FIT_UNBAKED' and checkpoint['context']==x['context'] and checkpoint['raw_pose'],'CHECKPOINT_NOT_SOURCE_BOUND'
 assert [z['frame'] for z in x['horse_clearance']]==[276]
 assert x['skin_sampler']['maximum_native_error']<=5e-6 and x['skin_sampler']['topology_checked'] and x['skin_sampler']['first_and_final_verified']
 assert x['guard']['wrist_position']['value']<=1e-5 and x['guard']['wrist_rotation']['value']<=1.4 and x['quality']['wrist_bend']<=.65
 assert x['source_form_frame']==276
 gb=x['grasp_binding'];assert pk.file_hash(folder/gb['path'])==gb['sha256'];assert json.loads((folder/gb['path']).read_text())['source_frame']==276
 receipt=json.loads((folder/'guard-receipt438.json').read_text());assert not receipt['failed'] and receipt['checkpoint']==cp
 print('Actual native preservation/contact and pre-bake fit checkpoint verified; no artistic pass.',flush=True)
sys.argv=['scripts/grip481j_transport_only.py',step];runpy.run_path(sys.argv[0],run_name='__main__')
