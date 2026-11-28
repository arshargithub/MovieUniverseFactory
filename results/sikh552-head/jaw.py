from articulate import *
from measure_dress import close
if __name__=='__main__':
    with scope():
        close('groom',18,'The jaw is broader and new locks follow the surface. Two long lateral points and a short middle create an inverted arch at the hem. Image evidence withholds this version.',extra=('reveal',))
        dispatch_stage(load(OUT/'groom-c18-dress-run.json')['artifacts']['native'],loft.JAW_EDIT,'jaw','Rebalance the hem of the whole beard. Preserve its broad lower jaw, break up the dark locks with the actual portrait hair and blend the lower lip into the chin. Recheck hair clearance under the tucked cloth.',list(range(319,334)))
