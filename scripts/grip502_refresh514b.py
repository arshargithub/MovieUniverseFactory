"""Reviewed exact source refresh of unstarted514draft; no artistic cycle reset."""
from pathlib import Path
import json,copy
from movie_factory import production_workflow as w,production_knowledge as p,expert_planning as ep
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip502-fist/c514';C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';bind=lambda path:dict(path=path,sha256=p.file_hash(R/path))
with scope():
 s=C.state(T);assert s['cycle']==514 and s['planning_step']=='GROUNDING' and not s['planning_artifacts']
 b=p.read_json(R,'results/grip502-fist/c514/brief.json');(D/'brief-before-prefix-integration.json').write_text(json.dumps(b,indent=2)+'\n');src=copy.deepcopy(s['direction']['context_sources']);kt=p.read_json(R,b['knowledge_task'])
 changed=['src/movie_factory/retrospective.py','src/movie_factory/production_contracts.py','src/movie_factory/retro_trigger_codec502.py','tests/test_retro_trigger_codec502.py'];extra=['results/grip502-fist/PREFIX_REPAIR.json','results/grip502-fist/PREFIX_VERIFIED.json','.runtime/context-hygiene/runs/grip502-prefix-regression3/stdout.log']
 for k,v in b['source_bindings'].items():
  actual=bind(v['path'])
  if actual!=v:assert v['path'] in changed,('unreviewed',v['path']);b['source_bindings'][k]=actual
 for path in changed+extra:kt['inputs'][path]=p.file_hash(R/path);b['source_bindings'][path]=bind(path)
 for row in src:
  if row['binding']['path'] in changed:row['binding']=bind(row['binding']['path'])
 kp=b['knowledge_task'];(R/kp).write_text(json.dumps(kt,indent=2)+'\n');packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];(D/'knowledge-packet.json').write_text(json.dumps(packet,indent=2)+'\n');b['knowledge_digest']=packet['packet_digest'];b['source_bindings'][kp]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp);b=ep.seal_planner_response(b);(D/'brief.json').write_text(json.dumps(b,indent=2)+'\n')
 C.refresh_unstarted_bindings438(T,b,src,bind('results/grip502-fist/DIRECTOR502.md'),dict(repair=bind(extra[0]),verification=bind(extra[1]),tests=bind(extra[2])),'grip502-refresh514-prefix-integration')
 print('514draft sources refreshed; same target, authority, counter and history')
