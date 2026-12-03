from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
import produce as p
folder=Path('results/sikh577-drape')
with p.scope():
 s=p.c.state(p.TASK); direction=s['direction']; kt=direction['knowledge_task']
 src=direction['context_sources']
 for row in src:
    if p.bind(row['binding']['path'])!=row['binding']:raise RuntimeError('Changed grounding source '+row['binding']['path'])
 packet=p.pk.task_packet(p.ROOT,p.load(kt))
 print(packet['dispatch_ready'],packet.get('blockers'),flush=True)
 if direction['knowledge_digest']!=packet['packet_digest']:
    p.c.reground(p.TASK,src,kt,packet['packet_digest'],'Reviewed release 576, its rear neckline and strap failures and retired method, and the new tactical continuation directive. Preserve the existing ledger and artistic decisions.','sikh577-ground')
 plan=p.load('results/sikh576-jacket/task.json')
 plan.update(id='sikh577-posed-wardrobe',intent='Judge coordinated shoulder fabric and independently fitted leather at bars, during reach and at the ear.',query='pose-dependent tailoring shoulder neck leather strap width continuity costume')
 for path in ['results/sikh576-jacket/disposition.md','results/sikh577-drape/director.txt','docs/knowledge/PARENT_GRANT_554.md']:
    plan['inputs'][path]=p.bind(path)['sha256']
 p.write(folder/'task.json',plan)
