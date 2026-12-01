"""Record a withheld multi-view candidate before its independent visual inspection."""
from produce import *
from review import execute
slug, cycle = sys.argv[1], int(sys.argv[2])
folder = here/f'{slug}-{cycle}-review'
unit = load(crown_plan.new)['units'][0]
checks = load(here/f'builder{cycle}-hold.json')
with scope():
    state=c.state(TASK)
    assert state['cycle']==cycle
    execute(folder,state,unit,'Inspect the four visual findings recorded on this native candidate.',held=True,checks=checks)
