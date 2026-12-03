import sys
sys.path.insert(0,'results/sikh565-crown')
import produce as p
with p.scope():
    c=p.c;s=c.state(p.TASK)
    assert s['cycle']==363 and s['stage']=='EXECUTING'
    d=s['direction']
    c.reground(p.TASK,d['context_sources'],d['knowledge_task'],d['knowledge_digest'],
        '42 tests passed. Only the exact seated jacket diagnostic recipe was admitted for this work unit. The refused first dispatch produced no native. Preserve the same outfit, scope, grant and history.',
        'sikh578-layered-operation-grounding')
