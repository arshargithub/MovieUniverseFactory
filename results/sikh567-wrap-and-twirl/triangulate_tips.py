"""Recover the two tip curves in three dimensions from registered front/portrait marks."""
import json
from pathlib import Path
import numpy as np
out=Path('results/sikh567-wrap-and-twirl')
def camera(k):
    p=Path('.runtime/factory-native')/f'sikh552-rider-face-turban-c283-twirlfollicleroot567-{k}/frames.json'
    return np.array(json.loads(p.read_text())['frames'][0]['camera_matrix'])
front,quarter=camera('front'),camera('left')
scale=768/(3.82*1.15)
def quarter_x(fx,fy,depth):
    loc=front[:3,3]+np.column_stack([fx-384.,384.-fy,depth])@front[:3,:3].T/scale
    p=(loc-quarter[:3,3])@quarter[:3,:3]*scale
    return 384.+p[:,0],384.-p[:,1]
marks={
    'left':[[331,446,422],[321,453,413],[312,458,405],[304,461,399],[297,460.5,392],[291,457.5,387],[288.8,453,384.5],[289.8,449,385.7],[293,446.5,389],[297,445.3,392.5],[300,446.0,395.5]],
    'right':[[437,445,506],[445,452,511],[451,456.5,515],[458,460,520],[464.5,461,525.5],[470,458.7,530],[473.6,455,533],[474.1,452,533.3],[473,449.8,532.4],[470.8,447.9,530.6],[468.5,447.3,529]]
}
curves={}
for side,points in marks.items():
    a=np.array(points,float);x,y,hx=a.T
    zero,_=quarter_x(x,y,np.zeros(len(x)));one,_=quarter_x(x,y,np.ones(len(x)))
    z=(hx-zero)/(one-zero)
    actual,hy=quarter_x(x,y,z)
    assert np.max(abs(actual-hx))<.001
    curves[side]=np.column_stack([x,y,z])
    print(side,np.round(hy,1).tolist())
np.savez_compressed(out/'twirl-triangulated.npz',**curves)
