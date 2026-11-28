from resume import *
with scope():
    old=100;new=150
    a=emit('task-allocation-150.json',dict(decision='approve_task_allocation',task=TASK,old_allocation=old,new_allocation=new,human_source=bind(D/'director.txt')))
    c.governance(TASK,'task_allocation',dict(task=TASK,allocation=new,authority=a),'sikh553-allocate150')
    print(c.governance_status(TASK)['remaining'])
