from section_evidence import *
from adjudicate import examine
from learning_review import run

if __name__=='__main__':
    with scope():
        state=c.state(TASK);g=c.governance_status(TASK);assert state['cycle']==20 and g['decision']=='STOP_AND_REALLOCATE'
        d=OUT/'jaw-19';q=load(d/'independent-input.json');q['candidate']['version']='Retained native cycle 19. Cycle 20 produced no replacement.';(d/'independent-input.json').write_text(json.dumps(q,indent=2)+'\n');run(d)
        review=dict(cycle=state['cycle'],native_cycle=19,native=q['candidate']['artifacts']['native'],observations=['The broader jaw and uninterrupted center correct the egg-shaped C17 and long lateral points in C18. The native hair looks heavier along the bottom and less individually separated than the painted portrait, most clearly in the neutral oblique. I would prefer more breakup there.','The partial-coverage curl treatment was withheld during its collision test and did not produce a saved asset. This review is solely of the retained native 19.','The physical section and matched isolated ear show the tucked end under the outside of the crown and clear of the upper ear. The lid closure, side skin, actual direct rear and elevated reverse views hold.'],scope='Head-only stills, covered and released endpoints; disclose the remaining artistic difference and hand/shoulder motion boundary.',request_independent_read=True)
        (d/'builder-review.json').write_text(json.dumps(review,indent=2)+'\n');(d/'governance-before-independent.json').write_text(json.dumps(g,indent=2)+'\n');examine(d)
