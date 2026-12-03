"""Develop a face wrap held at the opposite ear by the upper corner of its free edge."""
import numpy as np
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import maximum_filter,gaussian_filter,distance_transform_edt
from scipy.optimize import brentq
from source_route import D,S,smooth
from fixed_cut_endpoints import G
from fabric_proof import actual_crossings

def surface():
    radial=G['radius']
    smooth_field=maximum_filter(radial,(5,5))
    smooth_field=np.maximum(smooth_field,gaussian_filter(smooth_field,(2,4)))+.045
    return RegularGridInterpolator((G['z'],G['angle']),smooth_field,bounds_error=False,fill_value=None)

def corner(base,lean=.35,width=2.055):
    chart=np.load(S/'measured-ear-pocket.npz')
    def field(k):
        a=chart[k];ii=distance_transform_edt(~np.isfinite(a),return_distances=False,return_indices=True)
        return RegularGridInterpolator((chart['z'],chart['y']),a[tuple(ii)],bounds_error=False,fill_value=None)
    crown=field('crown');skin=field('skin');actor=surface()
    mid=base.mean(1);bear=np.unwrap(np.arctan2(mid[:,0],-mid[:,1]))
    out=base.copy().astype('d');m=out.shape[1]
    u=np.linspace(0,1,m)
    for j in range(10,len(out)):
        src=base[j];b=bear[j];emerge=smooth((j-10)/20)
        ear=smooth((j-55)/18);near=smooth((j-45)/18)
        top=(1-near)*(.12+.075*np.sin(b))+near*src[-1,2]
        anch=src[-1]
        # A folded upper corner of the free edge is held. Below it the
        # edge falls diagonally toward the jaw and is free to follow the face.
        c=.80
        def profile(span):
            z=top-span*(1-u)
            h=b-(lean*(1-u)*near+.06*np.sin(np.pi*u)*np.cos(b))
            r=actor(np.c_[z,np.clip(h,G['angle'][0],G['angle'][-1])])
            # Bridge sparse hair tips and the hollow immediately below the jaw.
            r=np.maximum(r,np.interp(h,G['angle'],np.max(G['radius'][(G['z']>-.80)&(G['z']<.18)],axis=0))-.10*(1-u))
            r+=.028*np.sin(np.pi*(3.2*u+.32*j/77))**2
            p=np.c_[r*np.sin(h),-r*np.cos(h),z]
            if ear>0:
                endpoint=src[-1].copy();end_angle=np.arctan2(endpoint[0],-endpoint[1])
                lower=(c-u).clip(0)/c
                ze=src[24,2]-span*lower
                he=end_angle-lean*lower
                y=-np.cos(he)*(.88+.06*lower)
                coords=np.c_[ze,y]
                sk=skin(coords);oc=crown(coords)
                inside=(ze>np.interp(y,chart['y'],chart['hem'])-.012)
                boundary=np.where(inside,np.maximum(sk,oc),sk)+.024
                # Follow the original shell until the diagonal lip covers the
                # tucked corner. Preserve its already fitted points exactly.
                p2=np.c_[boundary,y,ze]
                im=int(round(c*(m-1)))
                p2[im:]=src[im:]
                trans=smooth((u-(c-.18))/.18)
                # Arrive at the bottom valley of the folded corner. Reusing
                # the preceding peak would drive the free edge back through it.
                continuation=src[im]-(c-u)[:,None]*width*(src[im+1]-src[im])/np.linalg.norm(src[im+1]-src[im])
                p2[:im]=p2[:im]*(1-trans[:im,None])+continuation[:im]*trans[:im,None]
                p=p*(1-ear)+p2*ear
            return p
        def width_at(span):return np.linalg.norm(np.diff(profile(span),axis=0),axis=1).sum()
        # The projected span can be smaller than the material width on the
        # curved face. Solve against strip length, rather than flattening it.
        lo,hi=.22,2.7
        for _ in range(18):
            half=(lo+hi)/2
            if width_at(half)>width:hi=half
            else:lo=half
        dst=profile((lo+hi)/2)
        if emerge<1:
            rad=mid[j,:2]/np.linalg.norm(mid[j,:2]);tan=np.array([-rad[1],rad[0]])
            d=np.diff(src,axis=0);other=np.diff(dst,axis=0)
            a=np.arctan2(d[:,2],d[:,:2]@rad);a=np.where(((d[:,:2]@rad)<0)&(a<0),a+2*np.pi,a)
            angle=np.arctan2(other[:,2],other[:,:2]@rad)
            phi=a+emerge*np.arctan2(np.sin(angle-a),np.cos(angle-a))
            along=(1-emerge)*(d[:,:2]@tan)+emerge*(other[:,:2]@tan)
            dx=np.sqrt(np.maximum(0,np.sum(d*d,axis=1)-along*along))
            rel=np.vstack([np.zeros(3),np.cumsum(np.c_[(dx*np.cos(phi))[:,None]*rad+along[:,None]*tan,dx*np.sin(phi)],0)])
            dst=rel-rel[-1]+(1-emerge)*src[-1]+emerge*dst[-1]
        out[j]=dst
    return out.astype('f')
if __name__=='__main__':
    q=np.load(D/'turned-weft-388.npz')['covered']
    for l in (.35,.60,.85):
        v=corner(q,l)
        print('azimuth',l,'crossings',len(actual_crossings(v)[0]),'lengths',np.round(np.linalg.norm(np.diff(v,axis=0),axis=2).sum(0)[::5]*87.72),'width',np.round(np.percentile(np.linalg.norm(np.diff(v,axis=1),axis=2).sum(1)*87.72,[0,50,100])),flush=True)
        np.savez_compressed(D/f'corner-bridge-{int(l*100)}.npz',covered=v)
