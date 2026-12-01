import sys
from pathlib import Path
sys.path.insert(0,'results/sikh555-rider')
from order import *
d=Path('results/sikh565-crown')
with scope():
 s=c.state(TASK);p=pk.task_packet(ROOT,load(OUT/'knowledge-task.json'));old=load('results/sikh564-crown/packet.json')
 assert {k for k in p if old.get(k)!=p[k]} <= {'packet_digest','current_authority511'}
 write(d/'packet.json',p)
 if s['direction']['knowledge_digest']!=p['packet_digest']:c.reground(TASK,s['direction']['context_sources'],s['direction']['knowledge_task'],p['packet_digest'],'C229 confirmed on the brow edge and blue courses. Director reopens overall silhouette and prominence of the undercloth. Preserve narrower evidence.', 'sikh565-source')
