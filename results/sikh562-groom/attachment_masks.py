"""Measure the occupied beard in native beauty/ID pairs before the new flyaway geometry."""
from pathlib import Path
import numpy as np
from scipy.ndimage import binary_closing,binary_fill_holes,distance_transform_edt as distance,gaussian_filter,label
from PIL import Image,ImageDraw
D=Path(__file__).resolve().parent
runtime=Path('.runtime/factory-native')
def image(cycle,slug,view):
    return np.asarray(Image.open(runtime/f'sikh552-rider-face-turban-c{cycle}-{slug}-{view}/frame.png').convert('RGB'),float)
def build():
    maps={};plate=Image.new('RGB',(800,228),'#202831');p=ImageDraw.Draw(plate)
    for i,view in enumerate(['front','profile','left','right']):
        photo=image(216,'lowerattachment562',view);ids=image(218,'lowerbodyid562',view)
        # Distinguish ownership from secondary illumination of the actual skin
        # or the surroundings. The main body is a single connected component.
        d=np.mean(abs(photo-ids),axis=-1);mask=(d>45)&(ids.mean(2)>82)
        mask[:377]=False;mask[:,0:100]=False;mask[:,660:]=False
        mask=binary_closing(mask,iterations=2)
        components,num=label(mask);sz=np.bincount(components.ravel());sz[0]=0
        mask=components==sz.argmax()
        # The test concerns detached hairs around the outer contour.
        # Enclosed eyelets inside the coat do not count as outside.
        mask=binary_fill_holes(mask);sd=distance(~mask)-distance(mask)
        maps[view]=np.clip(gaussian_filter(sd,.75),-40,80).astype('f2')
        edge=(sd>=-2)&(sd<=2);photo[edge]=[20,235,164]
        tile=Image.fromarray(np.uint8(photo)).crop((120,335,648,720));tile.thumbnail((199,199))
        plate.paste(tile,(i*200,25));p.text((i*200+7,6),view,fill='white')
    np.savez_compressed(D/'native-beard-occupancy.npz',**maps)
    plate.save(D/'attachment-boundaries.jpg',quality=96)
if __name__=='__main__':build()
