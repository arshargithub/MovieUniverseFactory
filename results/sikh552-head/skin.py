from articulate import *
from measure_dress import close

if __name__ == "__main__":
    with scope():
        close("lidproof",15,"Both eye masks close and the terminal edge reaches the upper ear. The bare-ear cutaway exposes a pale rectangular projection boundary in the scalp and nape.",extra=("ear-bare","ear-cutaway","blink-front"))
        dispatch_stage(load(OUT/"lidproof-c15-dress-run.json")["artifacts"]["native"],loft.SKIN_EDIT,"skin","Recover continuous skin color across the temple and behind the ear while preserving the photographed face and pinna, all fitted geometry, both cloth poses and the independent eye controls.",list(range(319,334)))
