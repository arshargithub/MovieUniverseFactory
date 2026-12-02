from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
import produce as p
cycle=int(sys.argv[1]);sys.argv[1:]=['definitions']
import fit_shamla as f
with p.scope():
    b=f.stages(*f.args)['STRATEGIZING']['brief']
    s=p.c.governance_status(p.TASK)['checkpoint']
    if s['action']=='investment_review':
        evidence=dict(remaining_work='The shoulder still needs a smooth supported turn, stronger cotton fold separation and the correct photographed width. The cover path will need separate re-patterning.',observed_rate='One support diagnosis and two comparable shoulder renders, with no final visual clearance.',alternative='Keep C307 as the source for a draped panel constructed on a torso pattern.',opportunity_cost='Limit the remaining shoulder fitting to the active window; this is a recurring main character.')
        path=f.D/f'investment-{cycle}.json';p.write(path,evidence)
        p.c.governance(p.TASK,'checkpoint_investment',dict(method='fit-released-shamla',decision='keep',review=p.bind(path)),f'shamla573-invest-{cycle}')
    if p.c.state(p.TASK)['cycle']==cycle:
        p.c.revise(p.TASK,b,p.bind(f.A),('Carry the outer pleat through from the neckline and let its shorter edge hang vertically. Verify the former hook, overlapping hem, side contact and both static states.' if cycle>=323 else 'The full reference review identified the hem as the remaining blocking silhouette feature. Form a shorter outer ply over a longer inner one and inspect the overlap from the front and shoulder.' if cycle>=322 else 'Use the fixed frontal silhouette and the actual shoulder-side failure. Smooth the path over the collar and form downward folds with a broader layered end.'),f'shamla573-cloth-{cycle}')
