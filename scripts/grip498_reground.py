"""Reconcile inspected497closure sources; preserve required source roles and history."""
import json,copy
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip498-thumb-index';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance'
with scope():
 s=C.state(T);src=copy.deepcopy(s['direction']['context_sources']);kt=copy.deepcopy(pk.read_json(R,s['direction']['knowledge_task']));changed=[]
 allowed={'docs/planning/RELEASE_01_STATUS.json','docs/engineering-intelligence/events.json'}
 for p,h in kt['inputs'].items():
  actual=pk.file_hash(R/p)
  if actual!=h:
   assert p in allowed,('UNREVIEWED_DRIFT',p);changed.append(p);kt['inputs'][p]=actual
 for r in src:
  p=r['binding']['path'];actual=pk.file_hash(R/p)
  if actual!=r['binding']['sha256']:
   assert p in allowed,('UNREVIEWED_SOURCE',p);r['binding']['sha256']=actual
 kt['id']='grip498-reground';kp='results/grip498-thumb-index/reground-knowledge.json';(R/kp).write_text(json.dumps(kt,indent=2)+'\n');packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers']
 next(r for r in src if r['binding']['path']==s['direction']['knowledge_task'])['binding']=dict(path=kp,sha256=pk.file_hash(R/kp))
 C.reground(T,src,kp,packet['packet_digest'],'Reviewed497closure: all five candidates failed,467partial progress retained; no accepted grip or motion, no model switch. Reconcile closure bookkeeping only, preserve artistic failures/limits.','grip498-reground497')
 (D/'REGROUND.json').write_text(json.dumps(dict(changed=changed,scope='Reviewed497closure records only; no status promotion or renewed limits.'),indent=2)+'\n');print('Regrounded',changed)
