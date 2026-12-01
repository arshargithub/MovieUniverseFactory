"""Repair evidence coverage on the same native candidate while preserving the first call."""
from produce import *
from review import execute
from shutil import copyfile
from PIL import Image
base=here/'crease565-248-review'
folder=here/'crease565-248-multiview-review'
folder.mkdir(exist_ok=True)
q=load(base/'independent-input.json')
assert q['candidate']['artifacts']['native']==load(base/'technical.json')['native']
# The native rendering is frozen. The registered trace already provides a
# revealing angle for the portrait. Supply intended head-scale evidence for
# the front and opposite too, independently of the enlarged comparison views.
views=[v for v in q['views'] if v['id']!='crest_and_nape']
del q['candidate']['artifacts']['crest_and_nape']
whole=bind(base/'three-views.jpg')
views.append(dict(id='full_head',role='intended',image=whole,cells=[CRIT+':'+k for k in cells]))
q['candidate']['artifacts']['full_head']=whole;q['views']=views
write(folder/'independent-input.json',q)
copyfile(base/'technical.json',folder/'technical.json')
checks=load(base/'builder-review.json')['checks']
with scope():
    state=c.state(TASK)
    assert state['cycle']==248
    execute(folder,state,load(crown_plan.new)['units'][0],'Same native candidate. Original builder judgments and full head-scale evidence.',checks=checks)
