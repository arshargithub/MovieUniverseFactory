"""Resolve the two native wearing states using the current reviewed jaw surface."""
import json
import argparse
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.ndimage import gaussian_filter, maximum_filter
from yarn_bias import area,shear,field,cells,overhead,obstacle,bend,smooth
from face_wrap_fit import lookup
from material_fit import fit,cloth_metric
from panel_checks import crossings
folder=Path('results/sikh555-rider')
parser=argparse.ArgumentParser()
parser.add_argument('--shoulder',default='wovenlength-106-review')
parser.add_argument('--pattern',default='superior-tuck.npz')
parser.add_argument('--out',default='current-temple-cotton.npz')
parser.add_argument('--raise-corner',type=float,default=0.)
parser.add_argument('--fit-hems',action='store_true')
args=parser.parse_args()
outcome=json.loads((folder/args.shoulder/'unit-outcome.json').read_text())
assert outcome['unit']=='shoulder'
evidence=json.loads((Path(outcome['native']['path']).parent/'patch-evidence.json').read_text())
skin=np.asarray(evidence['facial_surface']);current=maximum_filter(skin,size=(5,5),mode=('nearest','wrap'))
heights=(-3.34+np.arange(len(skin))*.026)
weight=smooth((-.29-heights)/.38)*smooth((heights+1.98)/.24)
# Use the incoming checked wrap for all other obstacles. Target only
# the swept jaw, avoiding a new unrelated constraint at its sewn crown.
surface=np.maximum(field,current)
angle=np.arange(skin.shape[1])*2*np.pi/skin.shape[1]
surface=np.where((heights[:,None]<-.39)&(heights[:,None]>-1.96)&(np.cos(angle)[None,:]>-.18),surface,-2.)
temple=(angle[None,:]>.93)&(angle[None,:]<2.05)&(heights[:,None]<.56)&(heights[:,None]>-.45)
surface=np.where(temple,np.maximum(surface,current),surface)
if args.fit_hems:
    right_cheek=(angle[None,:]>4.85)&(angle[None,:]<6.18)&(heights[:,None]>-.60)&(heights[:,None]<.42)
    surface=np.where(right_cheek,np.maximum(surface,current),surface)
with np.load(folder/args.pattern) as f:rest=f['rest'].astype(float);q=f['q'].astype(float)
assert np.array_equal(rest,np.asarray(evidence['cloth_controls']['Uncovered']).reshape(rest.shape))
row,col=np.indices(q.shape[:2])
if args.raise_corner:
    # Lift the patch seated above the ear in one piece; fair the extra rise
    # into the upper cheek selvage before solving the yarn lengths.
    q[:,:,2]+=args.raise_corner*smooth((row-57)/16)*smooth((col-2)/6)
pins=(row<8)|((row>=73)&(col>=8))
free=(~pins).ravel()
x,y,z=np.moveaxis(q,2,0);a=np.arctan2(x,-y);r=np.hypot(x,y)
push=np.maximum(0,lookup(surface,z,a)+.055-r)*~pins
push=np.maximum(push,gaussian_filter(push,(2.1,.7)))*~pins
target=q.copy();target[:,:,0]+=push*np.sin(a);target[:,:,1]-=push*np.cos(a)
if args.fit_hems:
    # In the right three-quarter camera the upper edge doubled sharply back
    # over the cheek. At the opposite jaw the lower edge rose above the hair.
    # Both edits use slack in the same panel, with the sewn and tucked ends fixed.
    upper=smooth((row-20)/7)*smooth((43-row)/7)*smooth((col-4)/6)
    fair=gaussian_filter(target,(3.7,.40,0),mode='nearest')
    target+=(fair-target)*upper[:,:,None]
    lower=np.exp(-.5*((row-57.8)/5.9)**2)*smooth((6-col)/6)
    target[:,:,2]-=.148*lower
    ids=np.arange(row.size).reshape(row.shape)
    top_ids=ids[24:42,10];hem_ids=ids[52:65,0]
    zrows=np.r_[top_ids,hem_ids]*3+2
    edge_z=sparse.eye(row.size*3,format='csr')[zrows]
    goals=target.ravel()[zrows]
    q=target.copy()
shape=bend@target.ravel()
for stiffness,anchor,iterations in ((.13,.045,65),(.05,.006,75),(.014,.0006,110),(.0025,.000035,105),(.00020,.000001,120)):
    def contact(v):
        j,r=obstacle(v,surface,.027,free)
        c,d=cells(v,surface);active=d>.022
        h,k=overhead(v)
        aa,ar=area(v,.14);ss,sr=shear(v,.36)
        matrices=[j*7,c[active]*7,h*12,bend*stiffness,aa*stiffness,ss*stiffness]
        residuals=[r*7,(d[active]-.022)*7,k*12,(shape-bend@v.ravel())*stiffness,ar*stiffness,sr*stiffness]
        if args.fit_hems:
            error=goals-v.ravel()[zrows]
            excess=np.r_[np.sign(error[:len(top_ids)])*np.maximum(0,abs(error[:len(top_ids)])-.012),np.minimum(0,error[len(top_ids):]+.010)]
            keep=abs(excess)>0
            matrices.append(4*edge_z[keep]);residuals.append(4*excess[keep])
        return sparse.vstack(matrices),np.concatenate(residuals)
    q=fit(rest,target,pins,contact,[(iterations,stiffness*.42,anchor,.014)],q)
metric=cloth_metric(rest,q); hits=crossings(q)[0]
print(metric,'self crossings',len(hits),flush=True)
if max(abs(v-1) for v in metric['yarn_ratio'])>=.005 or len(hits):raise ValueError('Invalid current cloth fit')
np.savez_compressed(folder/args.out,rest=rest.astype('f'),q=q.astype('f'))
