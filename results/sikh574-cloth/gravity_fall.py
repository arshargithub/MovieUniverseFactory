"""Spend the remaining length of each material column downwards after it passes the shoulder."""
import json
import numpy as np
from pathlib import Path
from scipy.interpolate import PchipInterpolator
from pattern_proof import D,measure
from panel_checks import crossings
from fit_distance import form_hits

def fall():
    src=json.loads((D/'tucked-panel.json').read_text())
    panel=np.array(src['released']);base=panel.copy()
    nr,nc=panel.shape[:2];rest=np.load(D/'native-pattern.npz')['rest'];ds=4.17/(nr-1)
    # Anchor upper contact with the fitted rider. Lower columns are free under
    # gravity. Set their descent from the cut length, so longitudinal slack
    # cannot accumulate in horizontal ridges.
    first=27
    # Use the cloth's folded cross section at the shoulder as the opening
    # to the falling portion. The last edge has unequal levels because each
    # outer ply passes over a different portion of the shoulder.
    sec=panel[first].copy()
    u=np.linspace(0,1,nc)
    # A turned-back selvage; six unequal long vertical planes across the fall.
    coords=np.array([[0,.00],[.11,-.11],[.22,.00],[.17,-.08],[.30,-.15],[.48,-.02],[.55,-.10],[.69,-.025],[.82,-.14],[.93,-.05],[1.,-.10]])
    delta=np.diff(coords,axis=0)
    # Each transverse segment retains its original cut length.
    xy=np.vstack((np.zeros(2),np.cumsum(delta/np.linalg.norm(delta,axis=1)[:,None]*(2.05/(nc-1)),axis=0)))
    xy[:,0]+=(-1.15-xy[:,0].mean());xy[:,1]+=(-.71-xy[:,1].mean())
    # Increase width before the bottom of the shoulder, then carry the
    # same vertical plies down the chest instead of fanning at the hem.
    for i in range(first+1,nr):
        frac=(i-first)/(nr-first-1)
        s=np.clip(frac/.58,0,1);mix=s*s*(3-2*s)
        incoming=np.diff(sec[:,:2],axis=0)
        ending=np.diff(xy,axis=0)
        angle0=np.arctan2(incoming[:,1],incoming[:,0])
        angle1=np.arctan2(ending[:,1],ending[:,0])
        angle=angle0+mix*np.angle(np.exp(1j*(angle1-angle0)))
        center=(1-mix)*sec[:,:2].mean(0)+mix*xy.mean(0)
        center+=np.array([.029*np.sin(4*frac),.013*np.sin(9*frac)])*np.sin(np.pi*frac)
        z=panel[i-1,:,2]-ds
        for _ in range(8):
            planar=np.sqrt(np.maximum(1.e-7,(2.05/(nc-1))**2-np.diff(z)**2))
            inter=np.column_stack([np.cos(angle),np.sin(angle)])*planar[:,None]
            goal=np.vstack((np.zeros(2),np.cumsum(inter,axis=0)))
            goal+=center-goal.mean(0)
            shift=goal-panel[i-1,:,:2]
            z=panel[i-1,:,2]-np.sqrt(np.maximum(0,ds**2-(shift*shift).sum(1)))
        panel[i,:,:2]=goal;panel[i,:,2]=z
    fit=Path('results/sikh573-shamla/tailoring-form.json')
    meta=measure(rest,panel,panel);meta['stand_intersection_rows']=form_hits(panel,json.loads(fit.read_text())).tolist()
    print(meta)
    # Preserve exact resolved widths along each row; the fall must also
    # be collision-checked after the upper-to-lower transition.
    src['released']=panel.round(7).tolist()
    return src
if __name__=='__main__':
    (D/'gravity-panel.json').write_text(json.dumps(fall(),separators=(',',':')))
