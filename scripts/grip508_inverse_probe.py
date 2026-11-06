"""Offline analysis of the exact original wrist registration; no Blender edits."""
from pathlib import Path
import json,numpy as np
R=Path.cwd();d=json.loads((R/'.runtime/factory-native/grip504-c534-gripTarget/donor502.json').read_text());A=np.asarray(d['matrix']);cs=np.asarray(d['source_centre']);ct=np.asarray(d['target_centre']);c=(np.array([-47.79553956198,178.89802184820,-746.47466731928])-cs)@A.T*.0009+ct;n=A@np.array([-.77204864698,.07018624063,-.63167616571]);n/=np.linalg.norm(n);r=d['wrist502'];t=np.asarray(r['target']);m=np.asarray(d['pose_forearm_axis']);u=np.cross(m,[0.,0.,1.]);u/=np.linalg.norm(u);q=np.cross(m,u);basis=np.column_stack([u,q,m]);B=basis@np.diag([*r['cross_section_ratios'],1.])@basis.T@np.asarray(r['rotation']);shaft=ct[:2];L=.055

def forward(v,jac=False):
 s=-(v-c)@n;x=np.clip(s/L,0,1);w=1-3*x*x+2*x*x*x;protected=(s>=L)|(np.linalg.norm(v[:,:2]-shaft,axis=1)<.033);w[protected]=0;delta=(v-c)@B.T+t-v;out=v+w[:,None]*delta
 if not jac:return out
 grad=(-6*x+6*x*x)/L;grad[(s<=0)|(s>=L)|protected]=0;J=np.eye(3)[None,:,:]+w[:,None,None]*(B-np.eye(3))[None,:,:]+delta[:,:,None]*(grad[:,None]*(-n)[None,:])[:,None,:];return out,J

def inverse(p,initial=None):
 v=np.asarray(p).copy() if initial is None else np.array(initial,float);history=[]
 for i in range(25):
  f,J=forward(v,True);error=f-p;history.append(float(np.max(np.linalg.norm(error,axis=1))))
  if history[-1]<1e-9:break
  step=np.linalg.solve(J,error[...,None])[...,0];v-=step
 return v,history
if __name__=='__main__':
 z=np.load(R/'.runtime/factory-native/grip506-c548-gripTarget/wrist506-source.npz');p=z['points'];corr=np.load(out_corr:=R/'results/grip508-wrist-alignment/source-registration-correspondence.npz');initial=corr['source'][corr['nearest']];v,h=inverse(p,initial);change=np.linalg.norm(v-p,axis=1);out=R/'results/grip508-wrist-alignment';np.savez(out/'inverse-registration-probe.npz',before=p,restored=v,cap=c,source_normal=n,forearm_normal=m)
 (out/'INVERSE_PROBE.json').write_text(json.dumps(dict(source_registration_degrees=float(np.degrees(np.arccos(np.clip(n@m,-1,1)))),cap_shift_m=float(np.linalg.norm(t-c)),maximum_recovered_displacement_m=float(change.max()),inverse_residuals_m=h,actual_native_correction=False,limitations='Offline inverse of known534registration only. Current550relief differs locally; native body/arm/cuff/contact and final views still need proof.'),indent=2)+'\n');print('inverse residual',h[-1],'max displacement',change.max())
