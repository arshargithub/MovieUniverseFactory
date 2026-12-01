"""Request an independent inspection of an explicitly withheld native test."""
from lower import *
import review
from movie_factory import ordered_units555
n=int(sys.argv[1])
folder=D/f'c{n}-surface'
checks=load(D/f'builder-hold-{n}.json')
criteria={'brow','opposite_form','source','portrait_form'}
assert {row['cell'] for row in checks}==criteria and any(row['status']=='FAIL' for row in checks)
with scope():
    state=c.state(TASK)
    assert state['cycle']==n
    unit=load(crown_plan.new)['units'][0];review.D5=D
    review.execute(folder,state,unit,'Withholding the current skin-seating proof.',held=True,checks=[dict(criterion=CRIT,**row) for row in checks])
