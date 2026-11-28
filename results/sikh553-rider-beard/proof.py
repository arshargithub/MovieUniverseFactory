from pathlib import Path
import sys
sys.path.insert(0,str(Path('results/sikh552-head').resolve()))
from articulate import *
from movie_factory.adapters.blender import sikh_rider_loft as loft
slug=sys.argv[1]
with scope():
    first=slug=='cheek'
    parent=load(OUT/('jaw-c19-dress-run.json' if first else 'cheek-c21-dress-run.json'))['artifacts']['native']
    edit=loft.GROOM_EDITS[0 if first else 1]
    reason='Replace the hard cheek cap with individually anchored growth. Check the released tail from the actual side of origin.' if first else 'Replace the beard outline with asymmetrically flowing, separating wavy locks and verify the covered and released actor.'
    extra=[319,323,334,335] if first else list(range(319,336))
    if not first:
        from measure_dress import close
        close('cheek',21,'Both cheeks now taper into the skin. The dark isolated cap seen in the matched left oblique is gone. The lower beard retains the blunt C19 outline, so there is no whole-beard pass.',extra=('reveal',))
    dispatch_stage(parent,edit,slug,reason,extra)
