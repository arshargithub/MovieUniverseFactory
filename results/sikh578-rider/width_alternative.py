"""Test a wider loose end, once doubled back on the shoulder and open over the neck."""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import PchipInterpolator
from source_route import smooth,D
from fabric_proof import actual_crossings
from buckle_clearance import contact,obstacles
from common_width_dressing import bank

def folded(rows,extra):
    out=rows.copy();v=np.linspace(0,1,rows.shape[1])
    for j,row in enumerate(rows):
        arc=np.r_[0,np.linalg.norm(np.diff(row,axis=0),axis=1).cumsum()];length=arc[-1]
        depth=extra/2/length;s=(length+extra)*v
        start=.57*length;stop=start+extra/2
        coord=np.where(s<=stop,s,np.where(s<stop+extra/2,2*stop-s,s-extra))
        p=np.stack([np.interp(coord,arc,a) for a in row.T],axis=1)
        # Each successive ply sits to the front. Turning the outer layer a
        # little above the original hem makes the layered end visible.
        phase=np.clip((s-stop+.06)/(extra/2+.12),0,1)
        p[:,1]-=.058*phase
        p[:,2]+=.21*phase*smooth((j-53)/24)
        blend=smooth((j-13)/13)
        out[j]+=blend*(p-row)
    return out

def opened(rows,extra):
    q=rows.copy();v=np.linspace(0,1,q.shape[1])
    for j,row in enumerate(rows):
        a=np.arctan2(row[:,0],-row[:,1]);r=np.linalg.norm(row[:,:2],axis=1)
        t=smooth((j-13)/11)*smooth((76-j)/9)
        lower=(1-v)**1.16
        z=row[:,2]-extra*t*lower*(.35+.65*np.cos(a)**2)
        floor=np.interp(z,[-3,-2.3,-1.8,-1.42,-1.,-.71,-.32,.20],[.66,.60,.55,.59,.77,.93,1.04,1.04])
        radius=r+t*lower*(floor+.025-r)
        # Three folds follow diagonal tension toward the secured corner.
        rr=radius+.065*t*np.sin(np.pi*v)*(.5+.5*np.cos(5.5*np.pi*v-1.1*np.sin(a)**2))
        q[j]=np.c_[rr*np.sin(a),-rr*np.cos(a),z]
    return q
if __name__=='__main__':
    raw=json.loads(next(Path('.runtime/factory-native').glob('*c400-mounted578-dress/patch-evidence.json')).read_text())
    a,b=[np.array(raw['native_render_paths'][k]) for k in ('released','covered')]
    for cm in (4.,7.,10.):
        drape=folded(a,cm/8.772);cover=opened(b,cm/8.772)
        delta=np.linalg.norm(np.diff(cover,axis=0),axis=2).sum(0)-np.linalg.norm(np.diff(drape,axis=0),axis=2).sum(0)
        row=dict(extra_cm=cm,released_self_crossings=len(actual_crossings(drape)[0]),covered_self_crossings=len(actual_crossings(cover)[0]),max_same_yarn_difference_cm=round(float(abs(delta).max()*8.772),2),midpoint_self_crossings=len(actual_crossings((cover+drape)/2)[0]),release_costume_hit_rows=[len(contact(drape,obj)) for obj in obstacles])
        print(json.dumps(row),flush=True)
        np.savez_compressed(D/f'broad-fold-{int(cm)}.npz',released=drape.astype('f'),covered=cover.astype('f'))
