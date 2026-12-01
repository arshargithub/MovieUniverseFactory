"""Review the same lip both in the full face and aligned at anatomical landmarks."""
from pathlib import Path
import sys,numpy as np
sys.path.insert(0,'results/sikh565-crown')
from boards import *
from PIL import Image
D=Path('results/sikh567-wrap-and-twirl')
def lip_refs():
    # Similarity, using the outer corners of the two nostrils, lower septum,
    # and middle of the lower lip. Do not fit the hair or any tip positions.
    anchors=[
       ([(346,406),(411,406),(381,418),(381,465)],
        [(346,403),(411,404),(382,416),(382,461)]),
       ([(450,399),(493,393),(477,410),(466,451)],
        [(452,410),(500,401),(480,422),(468,462)])]
    out=[]
    for ref,(original,native) in zip(refs(),anchors):
        m,b=similarity(original,native);out.append(warp(ref,m,b))
    return out
if __name__=='__main__':
    slug,n=sys.argv[1],int(sys.argv[2])
    originals=refs()
    for i,(k,box) in enumerate([('front',(263,389,505,510)),('left',(325,382,576,510))]):
        board(D/f'local-lip-{n}-{k}.jpg',[('Registered to whole face',originals[i]),('Registered to nose and lower lip',lip_refs()[i]),('Native',view(n,k,slug))],box,435)
