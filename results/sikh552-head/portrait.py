from articulate import *
from measure_dress import close
if __name__=="__main__":
    with scope():
        close("finish",8,"Turban has continuous broad cloth layers in both rear views and the beard no longer has steps. A stray ochre patch sits outside the center undercloth, the moustache occludes the native lip and the baked ocular color barely tracks the gaze. Withhold.")
        dispatch_stage(load(OUT/"finish-c8-dress-run.json")["artifacts"]["native"],loft.PORTRAIT_EDIT,"portrait","Close the mustache onto the actual actor, preserve the broad curls and nape folds, and fit independently rotating eyes and lid reconstruction using the verified Pashtun topology. Judge both neutral and reveal lighting.",list(range(319,328)))
