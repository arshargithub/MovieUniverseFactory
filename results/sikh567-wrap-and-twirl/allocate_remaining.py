"""Reconcile only the still-authorized portion of the original 50-cycle grant."""
import sys
from pathlib import Path
sys.path.insert(0,'results/sikh565-crown')
from produce import *
folder=Path('results/sikh567-wrap-and-twirl')
with scope():
    scope_limit=load(folder/'scope.json')['limit_including_diagnostics']
    state=c.state(TASK)
    g=c.governance_status(TASK)
    current=g['spent']+g['remaining']
    required=g['spent']+scope_limit-state['cycle']
    assert (scope_limit,required)==(298,294)
    if required>current:
        source=folder/'task-remaining-authority.json'
        write(source,dict(decision='approve_task_allocation',task=TASK,old_allocation=current,new_allocation=required,human_source=bind(folder/'director.txt')))
        c.governance(TASK,'task_allocation',dict(task=TASK,allocation=required,authority=bind(source)),'sikh567-original-grant-through298')
    print('Remaining task allocation:',c.governance_status(TASK)['remaining'])
