"""Remove the duplicated warm colour from the indigo side wrap in the UV map."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, maximum_filter

def restore(source, destination):
    image = np.asarray(Image.open(source).convert('RGBA')).copy()
    rgb = image[:, :, :3].astype(float)
    y, x = np.indices(image.shape[:2])
    warm = (rgb[:,:,0] - rgb[:,:,2] > -5) & (x>666) & (x<690) & (y>416) & (y<449)
    mask = gaussian_filter(maximum_filter(warm.astype(float),size=13),3)
    mask[(x<665)|(y>450)]=0
    # Sample a neighbouring length of this same diagonal indigo fold.
    patch = rgb[np.clip(y-28,0,len(y)-1),np.clip(x+26,0,len(x[0])-1)]
    image[:,:,:3] = np.rint(rgb*(1-mask[:,:,None])+patch*mask[:,:,None]).astype('uint8')
    assert np.array_equal(image[:,:665,:3],rgb[:,:665])
    Image.fromarray(image).save(destination)

if __name__=='__main__':
    restore(Path('.runtime/art-direction/sikh552-head/guides/cloth-final.png'),
            Path('results/sikh555-rider/indigo-crown-repaired.png'))
