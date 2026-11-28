from articulate import *
from measure_dress import close
if __name__=='__main__':
    with scope():
        close('jaw',19,'The two long flank tips have gone and the jaw carries more breadth, but the hem is too solid under oblique lighting. Reference has light through separated wavy locks around its perimeter.',extra=('left','reveal'))
        dispatch_stage(load(OUT/'jaw-c19-dress-run.json')['artifacts']['native'],loft.LOCKS_EDIT,'locks','Retain the reference breadth and blend partial strand coverage over the actual beard boundary. Compare both three-quarter views at reveal scale. Confirm every new hair layer is clear of the face cover.',list(range(319,334)))
