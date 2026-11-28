from articulate import *
from measure_dress import close
if __name__=="__main__":
    with scope():
        close("reveal",12,"The exposed face, direct rear and natural curled moustache hold, but the free end looks like a narrow twisted ribbon and the covered state has coarse ridges. Correct the physical endpoints and cloth shading on this derivative.")
        dispatch_stage(load(OUT/"reveal-c12-dress-run.json")["artifacts"]["native"],loft.TUCK_EDIT,"tuck","Fit the full-width released cloth to the shoulder side, let the opposite end tuck above the left ear, and soften the beard transition on both cheeks. Preserve the accepted direction of the finished crown and actual eye controls.",list(range(319,328)))
