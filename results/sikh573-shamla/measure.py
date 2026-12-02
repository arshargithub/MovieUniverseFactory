"""Read the garment's front silhouette on the neutral fitting form."""
from pathlib import Path
import json,sys
from PIL import Image
import numpy as np

n=int(sys.argv[1])
d=Path('results/sikh573-shamla')/f'c{n}-fit'
p=Path('.runtime/factory-native')/f'sikh552-rider-face-turban-c{n}-shamla573-front/frame.png'
a=np.asarray(Image.open(p).convert('RGB')).astype(float)
# Blue-dye pixels against the gray form. Do not use the sky/backdrop.
yy,xx=np.ogrid[:a.shape[0],:a.shape[1]]
dye=(a[:,:,2]-a[:,:,0]>10)&(a[:,:,0]<90)
mask=dye&(xx>165)&(xx<352)&(yy>350)&(yy<713)
rows={}
for y in (395,450,500,560,610,645,670):
    xs=np.where(mask[y])[0]
    if len(xs):rows[y]=int(xs[-1]-xs[0]+1)
crown=235 # manually measured C307 crown, same locked frontal projection.
metrics=dict(approx_crown_pixels=crown,visible_width_pixels=rows,lower_width_in_crowns=round(np.median([rows[y] for y in (560,610,645)])/crown,2),reference_lower_width_in_crowns=.62,limits='Approximate visible widths. Beard occlusion, material threshold and view direction affect comparison. Does not measure yarn lengths.')
d.mkdir(exist_ok=True);(d/'silhouette.json').write_text(json.dumps(metrics,indent=2)+'\n')
