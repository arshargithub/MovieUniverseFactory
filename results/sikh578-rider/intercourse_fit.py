"""Test a folded end between two courses above the ear on the measured head.

The cloth keeps its material breadth through the fold. Measure this trial before
changing the crown. A cut in a painted line does not establish a usable pocket.
"""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import distance_transform_edt
from fabric_proof import actual_crossings

D = Path(__file__).resolve().parent
def eased(t):
    t=np.clip(t,0,1)
    return t*t*(3.-2.*t)

def fit(chart, q):
    result=q.astype(float).copy()
    skin=chart['skin']
    crown=chart['crown']
    grids=(chart['z'],chart['y'])
    def field(a):
        ind=distance_transform_edt(~np.isfinite(a),return_distances=False,return_indices=True)
        return RegularGridInterpolator(grids,a[tuple(ind)],bounds_error=False,fill_value=None)
    outer,inner=field(crown),field(skin)
    # A compressed length of voile folds back on itself twice. Accumulate
    # segment lengths so that placing the cloth in the pocket cannot erase width.
    for j in range(47,len(q)):
        row=q[j];middle=row.mean(0)
        t=eased((j-46)/24.)
        xy=middle[:2]/np.linalg.norm(middle[:2])
        tang=np.array([-xy[1],xy[0]])
        seg=np.diff(row,axis=0)
        lengths=np.linalg.norm(seg,axis=1)
        dr=seg[:,:2]@xy
        tangent=(seg[:,:2]@tang)*(1.-t)
        angle=np.arctan2(seg[:,2],dr)
        angle=np.where((dr<0)&(angle<0),angle+2*np.pi,angle)
        # Rotate the five existing folds in their own cross-section. At
        # full compression the upper/lower leaves lie beside one another.
        end=np.where(dr>=0,np.pi/2+.045,3*np.pi/2-.045)
        theta=angle*(1-t)+t*end
        planar=np.sqrt(np.maximum(0,lengths**2-tangent**2))
        section=np.column_stack([np.cos(theta)*planar,np.sin(theta)*planar,tangent])
        radial,z,along=np.vstack([np.zeros(3),np.cumsum(section,axis=0)]).T
        radial-=radial.mean();z-=z.mean();along-=along.mean()
        z+=middle[2]+.18*eased((j-59)/15.)
        loc=middle[:2]+radial[:,None]*xy+along[:,None]*tang
        # The track is tangent to the side of the face at the opening.
        flatten=eased((j-58)/11.)
        y=loc[:,1]*(1-flatten)+flatten*(middle[1]+.12*(z-z.mean()))
        coords=np.column_stack([z,y])
        inside=eased((j-68)/6.)
        skin_x=inner(coords);shell_x=outer(coords)
        exterior=np.maximum(shell_x,skin_x)+.030
        under=(skin_x+shell_x)*.5
        sample=exterior*(1-inside)+under*inside
        slope,intercept=np.polyfit(z-z.mean(),sample,1)
        angle=-np.arctan(.18)
        dz=z-z.mean()
        along_surface=radial*np.cos(angle)-dz*np.sin(angle)
        pitched=radial*np.sin(angle)+dz*np.cos(angle)
        # One tangent face spans the stack. Independent point projections
        # onto skin introduce crossings whenever two plies cross a mesh edge.
        z=z.mean()+dz*(1-flatten)+pitched*flatten
        y=loc[:,1]*(1-flatten)+flatten*(middle[1]+.12*(z-z.mean()))
        coords=np.column_stack([z,y])
        floor=np.max(inner(coords)+.016-along_surface)
        outside=np.max(np.maximum(outer(coords),inner(coords))+.026-along_surface)
        ceiling=np.min(outer(coords)-.024-along_surface)
        under=max(floor,.5*(floor+ceiling))
        cx=outside*(1-inside)+under*inside
        x=loc[:,0]*(1-flatten)+flatten*(cx+along_surface)
        valid=RegularGridInterpolator(grids,skin,bounds_error=False,fill_value=np.nan)(coords)
        if np.any(np.isfinite(valid)) and j>=50:
            x+=max(0.,np.nanmax(valid+.022-x))
        result[j]=np.column_stack([x,y,z])
    return result.astype('f')

if __name__=='__main__':
    path=Path('.runtime/factory-native/sikh552-rider-face-turban-c381-mounted578-dress/measured-ear-pocket.npz')
    chart=np.load(path)
    cloth=np.load(D/'seated-bearing-377.npz')['covered']
    q=fit(chart,cloth)
    width=np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1)*87.72
    warp=np.linalg.norm(np.diff(q,axis=0),axis=2)*77/4.17
    np.save('/private/tmp/mf578-pocket-fold.npy',q)
    print('crossings',len(actual_crossings(q)[0]),'width',width.min(),width.max(),'warp',np.percentile(warp,[0,1,50,99,100]))
    print('by course',[(j,round(float(width[j]),1)) for j in range(48,78,2)])
