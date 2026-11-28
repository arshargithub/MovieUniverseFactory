"""Inspect actual renders and native receipts without substituting metrics for design judgment."""
import json,sys
from pathlib import Path
import numpy as np
from PIL import Image
from fit import *
def capture(slug,cycle):
    d=OUT/f"{slug}-{cycle}";q=load(d/"independent-input.json")
    native=q["candidate"]["artifacts"]["native"]
    def run(name):return load(OUT/f"{slug}-c{cycle}-{name}-run.json")
    def img(name):return np.asarray(Image.open(run(name)["artifacts"]["frame"]["path"]).convert("RGB"),dtype=np.int16)
    names=[*rh.VIEWS.values(),*[rh.CHECK_VIEWS[f][0] for f in range(319,328)]]
    for n in names:
        r=run(n)
        if r["status"]!="RETURNED" or r["parent"]!=native or load(r["artifacts"]["scripts"]["path"])["blocked_drivers"]:raise RuntimeError(n)
    source=load(load(OUT/"c4-fit-run.json")["artifacts"]["snapshot"]["path"])
    snap=load(run("dress")["artifacts"]["snapshot"]["path"])
    native_shape=snap["Sikh rider head"]["positions"]==source["Sikh rider head"]["positions"]
    eye={}
    for root,gaze,blink,boxes in (("return-front","gaze-front","blink-front",[(292,358),(401,470)]),("returned","gaze","blink",[(244,308),(341,403)])):
        base=img(root)
        for n in (gaze,blink):
            delta=np.abs(img(n)-base).mean(2);eye[n]=[int(np.sum(delta[300:365,lo:hi]>14)) for lo,hi in boxes]
            if min(eye[n])<25:raise ValueError(n+": insufficient bilateral evidence")
    eq=np.array_equal(img("front"),img("return-front"))
    if not native_shape or not eq:raise ValueError("NEUTRAL_RETURN_REQUIRED")
    dgt=bind(Path(native["path"]).parent/"patch-evidence.json")
    proof_eye_masks={}
    additional=[]
    old_clear=bind(".runtime/factory-native/sikh552-rider-face-turban-c14-clearance-dress/patch-evidence.json")
    if cycle>=15:
        additional=[rh.CHECK_VIEWS[f][0] for f in range(328,334)]
        for n in additional:
            r=run(n)
            if r["status"]!="RETURNED" or r["parent"]!=native:raise RuntimeError(n)
        for n in ("eye-mask-open","eye-mask-closed"):
            samples=img(n)
            proof_eye_masks[n]=int(((samples[270:380,250:517].min(2)>170)).sum())
        if proof_eye_masks["eye-mask-open"]<100 or proof_eye_masks["eye-mask-closed"]>4:
            raise ValueError("RIDER_EYEBALL_OCCLUSION:"+str(proof_eye_masks))
    source_eye=bind(".runtime/factory-native/sikh552-rider-face-turban-c11-eye-fit-dress/patch-evidence.json")
    text=dict(native=native,source_geometry_identical=native_shape,reopens_with_addon_disabled=len(names)+len(additional),source_vertices=18024,neutral_frame_pixel_identical_after_blink=eq,
        bilateral_eye_region_pixel_changes_over_14=eye,geometry_clearance=old_clear,latest_native_check=dgt,eyeball_mask_areas=proof_eye_masks,ocular_source=source_eye,
        dimensions="768 square proof frames",limitations="The two end states and still eye poses do not establish unwrap timing, cloth dynamics, an attached neck, or dialogue.")
    (d/"technical.json").write_text(json.dumps(text,indent=2)+"\n")
if __name__=="__main__":capture(sys.argv[1],int(sys.argv[2]))
