from articulate import *
from measure_dress import close
if __name__=="__main__":
    with scope():
        close("eye-fit",11,"Both eyes now move on fitted spheres, eyelids close and the brow stays intact. A regular triangular boundary makes the uniformly dark moustache look like two attached wings. The upper-lip silhouette needs the actual actor design.")
        dispatch_stage(load(OUT/"eye-fit-c11-dress-run.json")["artifacts"]["native"],loft.REVEAL_EDIT,"reveal","Conform the original moustache volume and wavy feathered edge to the actual fitted lip. Verify uncovered eyes and lips, closed cloth, elevated rear and independent light directions.",list(range(319,328)))
