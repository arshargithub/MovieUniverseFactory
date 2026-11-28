from pathlib import Path
import sys
sys.path.insert(0,str(Path('results/sikh552-head').resolve()))
from articulate import *
from movie_factory.adapters.blender import sikh_rider_loft as loft
with scope():
    parent=load(OUT/'cheek-c21-dress-run.json')['artifacts']['native']
    slug='waves-fit'
    reason='The C22 radial sampler missed lateral jaw because beard projects in front of skull axis. Place the same planned locks on the actual pre-inset mesh meridians. Retain C22 as an implementation failure. Verify actual covered and released groom together on this isolated derivative.'
    edit=loft.GROOM_EDITS[1]
    extra=list(range(319,336))
    if c.state(TASK)['cycle']==22:
        b=stages_for(parent,edit,slug,reason,extra)['STRATEGIZING']['brief']
        c.revise(TASK,b,bind('results/sikh553-rider-beard/director.txt'),reason,'sikh553-repair-c22-meridian')
    dispatch_stage(parent,edit,slug,reason,extra)
