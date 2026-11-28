import sys
from pathlib import Path
sys.path.insert(0,str(Path('results/sikh554-rider').resolve()))
import authority as base
from authority import *
from movie_factory import ordered_units555
D5=Path('results/sikh555-rider')
definition=D5/'order.json'
BEARD='The recurring rider’s beard falls from the chin and jaw, dark and broad with restrained natural waves. In true profile the lower face has an identifiable chin; the hair hangs under it and the outline does not balloon forward of the nose. The moustache grows from the lip and descends into the cheeks. Judge the exposed beard only.'
DRAPE='The same rider’s released cotton emerges behind his right ear and drapes toward the shoulder, with natural fabric weight and sufficient loose material. Preserve the cleared facial groom.'
COVER='The same material covers the lower face and reaches the far ear without stretching. Compare released and covered appearances with the same cleared groom and crown.'

def upstream_groom_profile():
    state=c.state(TASK)
    with closing(c.connect()) as con:
        _,_,clearances=ordered_units555.chain(ROOT,con,state)
    groom=next(row for row in clearances if row['unit']=='beard')
    candidate=load(groom['report']['path'])['candidate']
    if candidate['artifacts']['native']!=groom['native']:
        raise ValueError('The profile evidence belongs to a different native groom')
    return candidate['artifacts']['profile']
if __name__=='__main__':
    units=[]
    for name,target,phases in [('beard',BEARD,PHASES[:2]+(PHASES[4],)),('shoulder',DRAPE,(PHASES[2],PHASES[3])),('cover',COVER,(PHASES[5],))]:
        units.append(dict(name=name,target=target,references=[bind(MASTER),bind(G/'actor-turnaround.png')],edit_recipes=[pk.digest(dict(operation='nihang_patch',frame=310,**rh.PROFILE,edits=[edit(p)])) for p in phases]))
    if not definition.exists():write(definition,dict(task=TASK,authority=bind(D5/'director.txt'),units=units))
    ordered_units555.register(c,TASK,bind(definition),'sikh555-serial-appearance')
