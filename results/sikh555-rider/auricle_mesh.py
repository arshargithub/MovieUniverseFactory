"""Register the licensed donor's actual pinna triangles, including the back of its rim."""
import hashlib
from pathlib import Path
import numpy as np
from scipy.interpolate import RBFInterpolator
from PIL import Image
D=Path('results/sikh555-rider')
obj=Path('/Users/adisharma/Library/Application Support/Blender/5.2/extensions/user_default/mpfb/data/3dobjs/base.obj')
assert hashlib.sha256(obj.read_bytes()).hexdigest()=='8e761e6624b8f54536409135d1636da63b32486a90d4897f84e121d144f6fb4c'
v=[];fs=[];group=''
for line in obj.open():
    w=line.split()
    if not w:continue
    if w[0]=='v':v.append([float(i) for i in w[1:4]])
    if w[0]=='g':group=w[1]
    if w[0]=='f' and group=='body':fs.append([int(i.split('/')[0])-1 for i in w[1:]])
v=np.array(v);donor=np.column_stack(((v[:,2]-.03)/.93*255,255-(v[:,1]-6.62)/.98*255))
actor=np.array([(382,209),(352,242),(347,268),(360,307),(375,333),(410,373),(424,352),(414,291),(410,242),(405,225),(387,266),(390,304)])
landmarks=np.array([(125,66),(95,91),(89,120),(97,153),(116,177),(151,201),(165,189),(151,144),(158,105),(151,82),(124,113),(127,157)])
tgt=RBFInterpolator(landmarks,actor,kernel='thin_plate_spline',smoothing=3)(donor)
# Include the skin cuff around the outer helix. The native fit merges it
# gradually into the rider's existing temporal scalp on both sides of the head.
eligible=(v[:,0]<-.43)&(tgt[:,0]>294)&(tgt[:,0]<493)&(tgt[:,1]>156)&(tgt[:,1]<445)
polys=[face for face in fs if eligible[face].all()]
ids=np.unique(np.concatenate(polys));index={int(n):k for k,n in enumerate(ids)}
tris=np.array([[index[f[0]],index[f[j]],index[f[j+1]]] for f in polys for j in range(1,len(f)-1)])
xyz=np.c_[tgt[ids],-v[ids,0]]
# Project the actor's photographic pinna onto those registered triangles.
marks=np.array([(382,207),(360,220),(350,241),(346,265),(351,291),(366,321),(379,344),(405,372),(414,373),(424,356),(414,320),(412,290),(404,281),(410,253),(406,227),(381,255),(380,290),(398,308)])
pixels=np.array([(194,56),(234,68),(254,99),(269,164),(260,224),(229,287),(191,351),(124,415),(92,416),(55,398),(74,328),(111,251),(110,216),(130,178),(143,107),(205,151),(200,231),(148,286)])/3.5+[321,151]
uv=RBFInterpolator(marks,pixels,kernel='thin_plate_spline',smoothing=4)(xyz[:,:2])/500
np.savez_compressed(D/'auricle-triangles.npz',xyz=xyz.astype('f'),uv=uv.astype('f'),tri=tris.astype('i'))
print(len(ids),len(tris),xyz.min(0),xyz.max(0),hashlib.sha256((D/'auricle-triangles.npz').read_bytes()).hexdigest())
