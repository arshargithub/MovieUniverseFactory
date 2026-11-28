from articulate import *
from measure_dress import close
if __name__=="__main__":
    with scope():
        close("articulate",7,"The release now fully exposes the face, FACS closes the lids, and the nape skin is filled. Hair still forms shelves under the chin and the crown has transverse and center seams. Reject overall.")
        dispatch_stage(load(OUT/"articulate-c7-dress-run.json")["artifacts"]["native"],loft.SMOOTH_EDIT,"finish","Fit the beard and turban to smooth anatomical envelopes, independently of color contrast inside each silhouette; retain the neutral uncovered state and both facial controls.",[319,320,321,322])
