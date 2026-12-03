from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
import produce as p
from movie_factory import ordered_units555 as units
from movie_factory.adapters.blender import sikh_rider_loft as loft
with p.scope():
    c=p.c;task=p.TASK;st=c.state(task)
    pkg=Path('results/sikh576-jacket/order.json')
    with c.connect() as con:
        definition,plan,cleared=units.chain(p.ROOT,con,st)
    assert st['cycle']==365 and len(cleared)==1 and cleared[0]['unit']=='seated_jacket'
    chain=cleared[0]; nxt=plan['units'][1]
    def recipe(edit):return dict(operation='nihang_patch',edits=[edit],frame=310,**p.rh.PROFILE)
    recipe0,recipe1=recipe(loft.PATTERN_EDIT),recipe(loft.MOUNTED_SHAMLA_EDIT)
    method='fixed-material-on-qualified-seated-coat'
    path=Path('results/sikh578-rider/mounted-handoff.json')
    p.write(path,dict(definition=definition,parent=chain['native'],next_unit=nxt['name'],target=nxt['target'],method=method,recipe=recipe1,base_recipe=recipe0,limit=6,total_limit=18))
    c.governance(task,'checkpoint_advance_unit',dict(window='outer578-first',next_unit=nxt['name'],receipt=chain['receipt'],plan=p.bind(path)),'sikh578-coat-to-shamla')
    d=path.parent
    test=p.load('results/sikh574-cloth/window.json')
    test.update(hypothesis='One fixed-width indigo panel can be fitted against the actual verified posed coat and leather to reach the far ear and rest on the near shoulder without stretching the material.',coverage=['covered and released actual motorcycle poses','straight frontal','shoulder-side oblique and reverse','intact original face and crown','both measured material states'],falsifier='Exposed gaps through the face or ear, loss of material breadth, self-crossing cloth, hovering at the coat, or flat rectangular fall.')
    wp=d/'mounted-window.json';p.write(wp,test)
    c.governance(task,'checkpoint_open',dict(method=method,limit=6,plan=p.bind(wp)),'sikh578-mounted-first')
    units.register_method(c,task,nxt['name'],recipe1,'sikh578-mounted-first','sikh578-mounted-bind')
    direction=st['direction']
    c.reground(task,direction['context_sources'],direction['knowledge_task'],direction['knowledge_digest'],'Reviewed the exact two-review coat clearance and successor operation. Refresh its engine binding for the cloth fitting, keeping the original sources and authority.','sikh578-mounted-reground')
