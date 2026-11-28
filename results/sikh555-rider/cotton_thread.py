"""A repeating plain-weave relief map for the turban's fitted free end."""
from pathlib import Path
import numpy as np
from PIL import Image


def relief(size=512, count=16):
    y,x=np.mgrid[:size,:size]*count/size
    tau=2*np.pi
    u=x+.066*np.sin(tau*y/count)+.024*np.sin(tau*(x+3*y)/count)
    v=y+.05*np.sin(tau*2*x/count)+.021*np.sin(tau*(4*x-y)/count)
    def strand(across, along, direction):
        k=np.floor(across+.5)
        centre=across-k
        roundness=np.sqrt(np.maximum(0,1-(centre/.506)**2))
        # A single yarn travels continuously over and under its neighbours.
        # At the shared edge of two strands the rounded yarn body approaches zero.
        crossover=.5+direction*.5*np.cos(np.pi*(along+k))
        twist=np.cos(tau*(3.5*centre+.5*along+.125*k))
        return roundness*(.22+.65*crossover+.056*twist)
    z=np.maximum(strand(u,v,1),strand(v,u,-1))
    return Image.fromarray(np.uint8(np.rint(np.clip(.065+z,0,1)*255)))


if __name__=='__main__':
    relief().save(Path(__file__).with_name('fine-cotton-yarn.png'))
