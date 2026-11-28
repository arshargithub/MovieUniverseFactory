from pose_review import record_failure
from articulate import *

if __name__ == "__main__":
    with scope():
        record_failure("skin",16,"Blender's HSV node retained RGB socket identifiers. No native output was written. Use the saturation component by index.")
        dispatch_stage(load(OUT/"lidproof-c15-dress-run.json")["artifacts"]["native"],loft.SKIN_EDIT,"temple","Complete missing skin behind the ear using the native HSV saturation socket and existing photo where valid. Check the bare head, physical tuck, released head and eye poses.",list(range(319,334)))
