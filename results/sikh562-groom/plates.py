"""Build all same-revision review plates and protected-region checks after native renders return."""
import sys
from pathlib import Path
import json
import mouth, preview, portrait, verify, views, sightline
from orientation import scores
from mouth import warp, frame, REF, M, B
def make(slug,cycle):
    for produce in [views.build,mouth.build,portrait.build,preview.build,sightline.proof,verify.check]:
        produce(slug,cycle)
    p=Path(__file__).resolve().parent/f'orientation-{cycle}.json'
    p.write_text(json.dumps({'measure':'Horizontal share of anisotropic energy in the registered lower beard, by Gaussian radius in pixels.',
        'study':scores(warp(REF,M,B)),'native':scores(frame(slug,cycle,'front')),
        'limits':'This area excludes the upper cheek, perimeter and lips. Directional agreement alone does not establish matching anatomy or hair.'},indent=2)+'\n')
if __name__=='__main__':make(sys.argv[1],int(sys.argv[2]))
