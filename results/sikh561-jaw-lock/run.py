"""Scope the existing controller to the Director's reopened beard correction."""
import runpy
import sys
from pathlib import Path

sys.path.insert(0,str(Path('results/sikh555-rider').resolve()))
from order import *
import articulate

admit_existing=articulate.admit_change
def admit_measurements():
    admit_existing()
    runpy.run_path('results/sikh556-beard/allowance_review.py')
articulate.admit_change=admit_measurements
saved=articulate.dispatch_stage
here=Path('results/sikh561-jaw-lock')
def dispatch(parent,change,slug,reason,extras):
    original=articulate.stages_for
    def stages(*args):
        plan=original(*args); brief=plan['STRATEGIZING']['brief']
        brief['intent']='Refine the recurring Sikh rider’s beard against the approved v03 portrait and turnaround. Judge the silhouette, tapered lower locks, the breaks between the waves, cheek growth and continuity with the moustache. Preserve the C149 face and turban. The open low-angle nose issue belongs to the whole-head decision.'
        for p in ['brief.md','director.txt']:
            ref=bind(here/p);brief['source_bindings'][ref['path']]=ref
        brief['work_unit']['primary_outcome']='Follow a complete lock from its cheek roots into longer overlapping jaw hairs in both profile and oblique. Preserve skin, facial width, moustache, lower outline and opposite cheek.'
        brief['early_proof']=(here/'brief.md').read_text()
        if slug=='jawowner561':
            brief['work_unit']['primary_outcome']='Diagnose which native surfaces are visible on either side of the retained C182 cheek ridge. False-colour object control only.'
            brief['early_proof']='Register the unlit object colours to the source profile and near-oblique camera. Preserve material alpha. No artistic qualification.'
        brief['expert_plan']['challenge']['plan_digest']=articulate.ep.plan_digest(brief)
        return plan
    articulate.stages_for=stages; articulate.A=here/'director.txt'
    brief=stages(parent,change,slug,reason,extras)['STRATEGIZING']['brief']
    if c.state(TASK)['direction']['intent']!=brief['intent']:
        c.revise(TASK,brief,bind(here/'director.txt'),'Reopen beard only under the new director feedback. Preserve nasal limitation as a separate recorded finding.', 'sikh556-reopen-beard-direction')
    saved(parent,change,slug,reason,extras)
articulate.dispatch_stage=dispatch
runpy.run_path('results/sikh555-rider/run.py')
