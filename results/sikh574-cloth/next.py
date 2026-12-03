import sys
from pathlib import Path
n=int(sys.argv[1]); sys.argv[1:]=['definitions']
import fit_native as f
p=f.p
with p.scope():
    state=p.c.state(p.TASK)
    if state['cycle']==n:
        brief=f.stages(*f.args)['STRATEGIZING']['brief']
        cause='Cut the garment in the evaluated neutral and seated anatomy below the base of the neck. Entire retained face, crown, shoulders and the bandolier must read together. Review the same seated donor in two diagnostic projections.' if n==327 else 'Spread the cloth before it reaches the shoulder. Keep the same gathered root, and give the exposed panel continuous, opaque indigo cotton. Test the dressed edge against the cross-collar as well as the bare support.'
        if n==328:
            cause='Join the neck of the retained head to a measured collar ring, shorten the unsupported strap tips, and settle the broad cloth panel against the actual posed garment. Test collisions and compare the hem in front and in profile.'
        p.c.revise(p.TASK,brief,p.bind(f.A),cause,f'shamla574-refit-{n}')
