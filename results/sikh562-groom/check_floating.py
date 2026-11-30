"""Find visible pieces of a newly added rim that are separated from the baseline beard by air."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.ndimage import binary_dilation,label
from attachment_masks import image,D
def test(slug,n):
    maps=np.load(D/'native-beard-occupancy.npz',allow_pickle=False);counts={}
    for k in ['front','profile','left','right']:
        sd=maps[k];base=image(216,'lowerattachment562',k);im=image(n,slug,k)
        # Compare real rendered brightness; a projected strand may still be
        # occluded by the native bust. Avoid low-amplitude sampling noise.
        delta=(base-im).mean(2);yy,xx=np.indices(sd.shape)
        ink=(delta>10)&(sd>-3)&(sd<38)&(yy>435)
        connected,m=label(binary_dilation(ink,iterations=1),structure=np.ones((3,3)))
        examples=[]
        for j in range(1,m+1):
            pixels=(connected==j)&ink
            if pixels.sum()<4:continue
            near=float(sd[pixels].min());far=float(sd[pixels].max())
            if near>2.8 and far>4.6:
                xs=xx[pixels];ys=yy[pixels]
                examples.append(dict(pixels=int(pixels.sum()),closest_px=round(near,1),box=[int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())]))
        counts[k]=examples
    (D/f'detached-segments-{n}.json').write_text(json.dumps(counts,indent=2)+'\n')
    print({a:len(b) for a,b in counts.items()})
if __name__=='__main__':test(sys.argv[1],int(sys.argv[2]))
