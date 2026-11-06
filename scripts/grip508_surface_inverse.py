"""Invert the actual piecewise-linear donor mesh, including cut-edge vertices."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0,str(Path(__file__).parent));import grip508_inverse_probe as a
from movie_factory.adapters.blender.nihang_grip_donor502 import parse_obj
R=Path.cwd();D=R/'results/grip508-wrist-alignment';P,F=parse_obj((R/'.runtime/assets/grip502-smithsonian/right-hand.obj').read_text());F=np.asarray(F);V=(P-a.cs)@a.A.T*.0009+a.ct;Y=a.forward(V);p=np.load(R/'.runtime/factory-native/grip506-c548-gripTarget/wrist506-source.npz')['points'];current=np.load(R/'.runtime/factory-native/grip508-r1-c552-gripTarget/alignment508.npz')['hand'];dist,ids=cKDTree(Y).query(p);q=V[ids].copy();uncertain=np.flatnonzero(dist>1e-6);T=Y[F];centres=T.mean(1);tree=cKDTree(centres);residual=[]
for start in range(0,len(uncertain),128):
 pick=uncertain[start:start+128];pts=p[pick];_,near=tree.query(pts,k=128);tri=T[near];x=pts[:,None,:];A=tri[:,:,0];B=tri[:,:,1];C=tri[:,:,2];ab=B-A;ac=C-A;ap=x-A;d00=(ab*ab).sum(-1);d01=(ab*ac).sum(-1);d11=(ac*ac).sum(-1);d20=(ap*ab).sum(-1);d21=(ap*ac).sum(-1);den=d00*d11-d01*d01;den=np.where(abs(den)>1e-30,den,1e-30);v=(d11*d20-d01*d21)/den;w=(d00*d21-d01*d20)/den;bary=np.stack([1-v-w,v,w],-1);project=A+v[...,None]*ab+w[...,None]*ac;inside=(bary>=-1e-10).all(-1);options=[np.where(inside[...,None],project,np.inf)];weights=[bary]
 for i,j in [(0,1),(1,2),(2,0)]:
  edge=tri[:,:,j]-tri[:,:,i];phase=np.clip(((x-tri[:,:,i])*edge).sum(-1)/np.maximum((edge*edge).sum(-1),1e-30),0,1);options.append(tri[:,:,i]+phase[...,None]*edge);b=np.zeros_like(bary);b[...,i]=1-phase;b[...,j]=phase;weights.append(b)
 options=np.stack(options,2);weights=np.stack(weights,2);ds=np.linalg.norm(options-x[:,:,None,:],axis=-1);flat=ds.reshape(len(pick),-1).argmin(1);it=flat//4;opt=flat%4;rows=np.arange(len(pick));chosen=near[rows,it];b=weights[rows,it,opt];q[pick]=np.einsum('ni,nij->nj',b,V[F[chosen]]);residual.extend(ds[rows,it,opt].tolist())
if max(residual,default=0)>1e-5:raise ValueError('Source face match failure '+str(max(residual)))
# Only the actual wrist-registration support changes. Keep bore/contact and all
# unaffected donor-fist vertices exactly as current550, including source rounding.
source_delta=np.linalg.norm(q-p,axis=1);fixed=(source_delta<2e-6)|(np.linalg.norm(current[:,:2]-a.ct[:2],axis=1)<.033);q[fixed]=current[fixed];contact=np.linalg.norm(current[:,:2]-a.ct[:2],axis=1)<.033
tri=np.load(R/'.runtime/factory-native/grip508-r1-c552-gripTarget/alignment508.npz')['hand_tri'];old=np.cross(current[tri[:,1]]-current[tri[:,0]],current[tri[:,2]]-current[tri[:,0]]);new=np.cross(q[tri[:,1]]-q[tri[:,0]],q[tri[:,2]]-q[tri[:,0]]);valid=np.linalg.norm(old,axis=1)>1e-12;opposing=int(np.count_nonzero(valid&(np.einsum('ij,ij->i',old,new)<=0)));degenerate=int(np.count_nonzero(valid&(np.linalg.norm(new,axis=1)<1e-12)))
np.savez(D/'restore550-surface.npz',before=current,restored=q,source_cap=a.c,source_normal=a.n,contact=contact)
(D/'SURFACE_INVERSE.json').write_text(json.dumps(dict(source_face_residual_max_m=max(residual),source_exact_vertices=int((dist<=1e-6).sum()),source_cut_vertices=len(uncertain),opposing_normals=opposing,new_degenerate_faces=degenerate,maximum_displacement_m=float(np.linalg.norm(q-current,axis=1).max()),frozen_fist_error=float(np.linalg.norm((q-current)[fixed],axis=1).max()),shaft_contact_error=float(np.linalg.norm((q-current)[contact],axis=1).max()),scope='Actual piecewise-linear registered source surface inverse, not pointwise analytic inverse at Boolean/cut points. Opposing-normal test retained for this bounded restoration; no native artistic result.'),indent=2)+'\n');print('max surface residual',max(residual),'opposing',opposing,'degenerate',degenerate)
