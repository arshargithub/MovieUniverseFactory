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
here=Path('results/sikh562-groom')
def dispatch(parent,change,slug,reason,extras):
    original=articulate.stages_for
    def stages(*args):
        plan=original(*args); brief=plan['STRATEGIZING']['brief']
        brief['intent']='Refine the recurring Sikh rider’s beard against the approved v03 portrait and turnaround. Judge the silhouette, tapered lower locks, the breaks between the waves, cheek growth and continuity with the moustache. Preserve the C149 face and turban. The open low-angle nose issue belongs to the whole-head decision.'
        for p in ['brief.md','director.txt']:
            ref=bind(here/p);brief['source_bindings'][ref['path']]=ref
        brief['work_unit']['primary_outcome']='Neighboring rooted wisps cross and separate over a short undercoat from temple through jaw. Natural density, distinct group directions and fine tips must persist across two actual camera angles.'
        brief['early_proof']=(here/'brief.md').read_text()
        if slug.startswith('mouth'):
            lip=bind(here/'lip-direction.txt')
            brief['source_bindings'][lip['path']]=lip
            brief['work_unit']['primary_outcome']='Expose both lips like the matched front study without detaching the moustache, changing the face or disturbing the prior cheek proof. Compare lips, central cleft and corners at the direct, source-oblique and true profile views.'
            brief['early_proof']='Use the identical native cameras to check upper vermilion height and visible width below the central moustache, lower lip and continuity at both corners. Compare the exact clean portrait with the registered study.'
        if slug.startswith('lower'):
            lip=bind(here/'lip-direction.txt');brief['source_bindings'][lip['path']]=lip
            brief['work_unit']['primary_outcome']='Make the lower beard read as neighboring natural waves across the native frontal and both obliques; keep the moustache seated and both lips visible. Protect the fit, profile, width and sideburn.'
            brief['early_proof']='Compare the whole frontal and both obliques, the registered lower perimeter, the matched lip control, and the true side at the exact revision. Reject a periodic brushed wave surface, opaque end shelf, point clusters, or hair appearing on lip skin.'
        brief['expert_plan']['challenge']['plan_digest']=articulate.ep.plan_digest(brief)
        return plan
    articulate.stages_for=stages; articulate.A=here/'director.txt'
    brief=stages(parent,change,slug,reason,extras)['STRATEGIZING']['brief']
    if c.state(TASK)['direction']['intent']!=brief['intent']:
        c.revise(TASK,brief,bind(here/'director.txt'),'Reopen beard only under the new director feedback. Preserve nasal limitation as a separate recorded finding.', 'sikh556-reopen-beard-direction')
    saved(parent,change,slug,reason,extras)
articulate.dispatch_stage=dispatch
runpy.run_path('results/sikh555-rider/run.py')
