"""Measure relative hair highlights in the two registered views of this actor."""
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from PIL import Image

def make():
    from trace_guides import paths, locations
    path = Path('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png')
    image = np.asarray(Image.open(path).convert('L').resize((1600, 534)), dtype=float)
    smooth = gaussian_filter(image, 1.3)
    contrast = smooth-gaussian_filter(image, 9)
    def sample(s, a):
        y=140+s*114
        xf,xp=locations(y,a)
        w=np.clip((abs(a)-.45)/1.05,0,1)
        return (1-w)*map_coordinates(contrast,[2*y,2*xf],order=1)+w*map_coordinates(contrast,[2*y,2*xp],order=1)
    s,a=np.meshgrid(np.linspace(0,1,164),np.linspace(-np.pi,np.pi,257),indexing='ij')
    surface=np.clip(sample(s,a)/17,-1,1)
    strands=sample(paths[:,:,0],paths[:,:,1])
    avg=np.median(strands[:,6:23],axis=1)
    np.savez_compressed(Path(__file__).with_name('study-relief.npz'),surface=surface.astype('f'),locks=avg.astype('f'))

if __name__=='__main__':make()
