from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
import produce as p
with p.scope():
    c=p.c;s=c.state(p.TASK);d=s['direction']
    assert s['cycle']==359 and s['stage']=='BRIEFING' and not s.get('planning_artifacts')
    c.reground(p.TASK,d['context_sources'],d['knowledge_task'],d['knowledge_digest'],
        'Reviewed the allowance reconciliation, its guarded replay and the unchanged garment scope. Carry the current stage implementation into this still-unstarted correction.',
        'sikh578-unchanged-grounding')
