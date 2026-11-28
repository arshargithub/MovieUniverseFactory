"""Read the top edge of the visible ochre belt without inferring a skeleton."""
import numpy as np
from PIL import Image

def angle(frame, record):
    x = round(540 * record['guard_facing']['0']['camera_eye'][0])
    rgb = np.asarray(Image.open(frame).convert('RGB'), dtype=float)[475:515, x-25:x+5]
    r,g,b = rgb.transpose(2,0,1)
    warm = (r > 40) & (r > 1.35*g) & (g > 1.6*b)
    edges=[]
    for i, column in enumerate(warm.T):
        hits=np.flatnonzero(column[:-1] & column[1:])
        if len(hits):edges.append((i,int(hits[0])))
    if len(edges)<26:raise ValueError('Insufficient visible sash in camera crop')
    columns, top=np.array(edges).T
    slope,intercept=np.polyfit(columns,top,1)
    if max(abs(top-slope*columns-intercept))>3:raise ValueError('Sash edge ambiguous in this exposure')
    return float(np.degrees(np.arctan(slope)))
