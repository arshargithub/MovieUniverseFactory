"""Reviewed source reconciliation, current-core mapping repair; no native launch."""
import copy,json,subprocess
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip502-fist';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3')
# Exact reviewed501 model-default diff was omitted from context catalog by501.
p=R/'docs/knowledge/context/rules.json';r=json.loads(p.read_text());before=subprocess.check_output(['git','show','aa7466cc^:AGENTS.md']);import hashlib
assert hashlib.sha256(before).hexdigest()==r.get('amendment501',{}).get('prior_core_sha256',r['core']['sha256'])
assert (R/'AGENTS.md').read_bytes()==subprocess.check_output(['git','show','aa7466cc:AGENTS.md'])
(D/'AGENTS.before501.md').write_bytes(before)
r['amendment501']=dict(source='results/grip501-form-diagnosis/MODEL_DIRECTOR501.md',preserved_core='results/grip502-fist/AGENTS.before501.md',prior_core_sha256=hashlib.sha256(before).hexdigest(),new_core_sha256=pk.file_hash(R/'AGENTS.md'),coverage='Exact reviewed501diff replaces only model-default paragraph; preserves42original rules and route mappings. Sol all-stage directive already active; no limit or art qualification change.',review='Exact aa7466cc parent/core/current byte comparison and displayed diff; context tests before production.')
r['core']['sha256']=pk.file_hash(R/'AGENTS.md');p.write_text(json.dumps(r,indent=2)+'\n')
with scope():
 s=C.state(T);src=copy.deepcopy(s['direction']['context_sources']);kt=copy.deepcopy(pk.read_json(R,s['direction']['knowledge_task']));changed=[]
 allowed={'docs/knowledge/context/rules.json','docs/planning/RELEASE_01_STATUS.json','docs/engineering-intelligence/events.json','tests/test_grip501.py'}
 for path,h in kt['inputs'].items():
  actual=pk.file_hash(R/path)
  if actual!=h:
   assert path in allowed,('UNREVIEWED',path);changed.append(path);kt['inputs'][path]=actual
 for row in src:
  path=row['binding']['path'];actual=pk.file_hash(R/path)
  if actual!=row['binding']['sha256']:
   assert path in allowed,('UNREVIEWED_SOURCE',path);row['binding']['sha256']=actual
 kp='results/grip502-fist/reground-knowledge.json';kt['id']='grip502-reground';(R/kp).write_text(json.dumps(kt,indent=2)+'\n');packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers']
 next(row for row in src if row['binding']['path']==s['direction']['knowledge_task'])['binding']=dict(path=kp,sha256=pk.file_hash(R/kp))
 C.reground(T,src,kp,packet['packet_digest'],'Reviewed501closure/test bindings. Director502rejects500fused thumb/index and missing whole fist; twenty additional cycles requested, not yet allocated. Preserve all stops/masters.','grip502-reground501')
(D/'REGROUND.json').write_text(json.dumps(dict(changed=changed,current_cycle=C.state(T)['cycle'],scope='Source reconciliation only; original task/history and acceptance retained.'),indent=2)+'\n')
print(C.state(T)['cycle'],C.state(T)['stage'])
