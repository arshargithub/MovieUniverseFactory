"""Distribute the extra warp at the narrow root and in soft diagonal cheek folds."""
from under_crown import *
from face_wrap_fit import skin,form,t,w,widths,smooth,lookup,PchipInterpolator,root,tip,obstacle,free
from cloth_clearance import cells
from scipy.ndimage import maximum_filter,gaussian_filter1d
from scipy.interpolate import PchipInterpolator
from material_fit import edges
import argparse
field=maximum_filter(np.maximum(skin,form),size=(7,5),mode=('nearest','wrap'))
za=-3.34+np.arange(len(field))[:,None]*.026;an=np.arange(176)[None,:]*2*np.pi/176
af=np.arccos(np.cos(an));ahead=np.maximum(np.cos(af),0)
# A smooth supporting envelope bridges gaps between individual beard clumps.
# The underside turns back toward the throat as it approaches the beard tip.
floor=(.61+.51*ahead**1.4)*(.78+.22*np.clip((za+2.1)/.48,0,1))
base=gaussian_filter(np.maximum(field,floor),sigma=(2.8,1.65),mode=('nearest','wrap'))
base=np.maximum(base,field-.024)
def model():
    angle=PchipInterpolator([0,.068,.135,.24,.35,.48,.57,.70,.83,1],
                            [root,-2.32,-2.12,-1.55,-.99,-.44,.025,.63,1.13,1.62])(t)
    top=PchipInterpolator([0,.065,.13,.23,.34,.48,.58,.70,.83,1],[-.49,-.60,-.70,-.55,-.37,-.13,.23,.21,.29,.36])(t)
    broad=widths[:,-1,None]
    az=angle[:,None]+(1-w)*(1.59*smooth((t-.45)/.55)-.33*smooth(t/.32)*(1-smooth((t-.28)/.28)))[:,None]
    slope=.91-.40*smooth((t-.57)/.42)-.16*(1-smooth((t-.18)/.22))
    z=top[:,None]-broad*(1-w)*slope[:,None]
    r=lookup(base,z,az)+.069
    # Bias folds: longer arcs under the chin blend into smaller gathers at the ends.
    amount=np.sin(np.pi*w)**.71
    r+=amount*(.025+.064*(1+np.sin(2*np.pi*(w*2.20-.59*t[:,None]+.17*np.sin(t[:,None]*5.3)))))
    guide=np.stack((r*np.sin(az),-r*np.cos(az),z),axis=2)
    f=(1-smooth(t/.135))[:,None,None]
    guide+=f*(p[0]-guide[0])
    f=smooth((t-.81)/.19)[:,None,None]*smooth((w-.71)/.29)[:,:,None]
    guide+=f*(tip-guide[-1,-1]);guide[0]=p[0]
    return guide
guide=model()
def outside(v,margin):
    # The reverse of the usual body collision. Limits slack ballooning off the cheek.
    def excess(pos):
        x,y,z=pos.T;r=np.hypot(x,y);a=np.arctan2(x,-y)
        return r-lookup(base,z,a)-margin
    g=excess(v);ids=np.flatnonzero((g>0)&free)
    cols=(ids[:,None]*3+np.arange(3)).ravel();rows=np.repeat(np.arange(len(ids)),3)
    d=np.column_stack([(excess(v[ids]+unit*.002)-excess(v[ids]-unit*.002))/.004 for unit in np.eye(3)]) if np.isscalar(margin) else None
    if d is None:
        x,y,z=v[ids].T;a=np.arctan2(x,-y);r=np.hypot(x,y)
        da=(lookup(base,z,a+.006)-lookup(base,z,a-.006))/.012
        dz=(lookup(base,z+.004,a)-lookup(base,z-.004,a))/.008
        d=np.stack((x/r+da*y/r**2,y/r-da*x/r**2,-dz),1)
    j=sparse.coo_matrix((-d.ravel(),(rows,cols)),shape=(len(ids),v.size)).tocsr()
    return j,g[ids]
def solve():
    init=guide.copy()
    pos=grid[:,-1]
    # A gentle diagonal appears at normal size, with an upper selvage held
    # near the cheek instead of standing out a long way in front of the face.
    margin=.125+.14*(np.sin(np.pi*w)**.7)+.045*(1-smooth(t/.2))[:,None]
    margin[0]=1.;margin=margin.ravel()
    target=guide.copy();shape=bend@gaussian_filter(guide,(1.2,.55,0),mode='nearest').ravel()
    for st,steps in ((.19,[(90,.27,.18,.1),(100,.14,.055,.055)]),(.11,[(90,.08,.012,.037)]),(.058,[(100,.035,.002,.018)]),(.02,[(110,.013,.0001,.012)]),(.003,[(140,.002,.000001,.007)]),(.0004,[(110,.0002,.0000001,.002)])):
        def check(v):
            a,b=obstacle(v,field,.036,free);c,d=cells(v,field);e,f=overhead(v);h,k=outside(v,margin)
            return sparse.vstack((a*8,c*6,e*14,h*9,bend*st)),np.r_[b*8,d*6,f*14,k*9,(shape-bend@v.ravel())*st]
        init=fit(p,target,pins,check,steps,init)
    print(cloth_metric(p,init),len(crossings(init)[0]),form_hits(init,proof['fitting_form']),max(overhead(init.reshape(-1,3))[1],default=0),max(outside(init.reshape(-1,3),margin)[1],default=0))
    np.savez_compressed(D/'tensioned-wrap.npz',q=init.astype('f'),rest=p.astype('f'))
if __name__=='__main__':solve()
