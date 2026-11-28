from fit import *
from pathlib import Path
import sys
slug=sys.argv[1];cycle=int(sys.argv[2]);d=OUT/f"{slug}-{cycle}";q=load(d/"independent-input.json")
record=dict(native=q["candidate"]["artifacts"]["native"],cycle=cycle,kind="Builder still-image assessment before the independent review",scope="Static head and two cloth states; simple ocular poses.",
    observations=["The narrowed, dark crown crosses the forehead and resolves around a high rear oval. The three posed sides share the same asymmetry, undercloth, nape and shoulder end.",
    "The exposed face reads adult, with a strong concentrated brow, a long nasal bridge and a full irregular beard. The upper-lip hair meets the cheek and follows the mouth in oblique light.",
    "The tucked end now covers the nose and moustache. Separate eye poses show a bilateral change of gaze and a full blink. The loose end, narrow at its side projection, needs the actual shoulder and moving hand for its animation test."],
    limit="Identity approval is the Director’s. The body interface and moving hand-to-ear reveal are the next unit.",request_independent_read=True)
(d/"builder-review.json").write_text(json.dumps(record,indent=2)+"\n")
