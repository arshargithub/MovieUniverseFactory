from pathlib import Path
import sys
cycle=int(sys.argv[1])
sys.argv[1:] = ['definitions']
import work
p=work.p;d=work.D
with p.scope():
    c=p.c;task=p.TASK;state=c.state(task);st=c.governance_status(task)['checkpoint']
    if state['cycle']!=cycle or st['action']!='select_window':raise ValueError('Expected a closed first window and an open parent grant')
    name='drape577-after-'+str(cycle)
    w=p.load(d/'window.json')
    w.update(responds_to=f'drape577-judge-{cycle}',hypothesis='The collar must enclose the body at the nape while the band loads the shoulder without sinking or arching away. Match the actual references as well as the ray controls.')
    target=d/f'window-after-{cycle}.json';p.write(target,w)
    method='pose-fitted-collar-and-cut-leather'
    c.governance(task,'checkpoint_open',dict(method=method,limit=5,plan=p.bind(target)),name)
    work.f.units.register_method(c,task,'seated_jacket',dict(operation='nihang_patch',edits=[work.loft.POSED_EDIT],frame=310,**p.rh.PROFILE),name,name+'-bind-method')
