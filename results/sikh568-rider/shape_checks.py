from pathlib import Path
import sys,json
sys.path.insert(0,'results/sikh567-wrap-and-twirl')
from fit_controls import *
from scipy.ndimage import gaussian_filter
p=Path('results/sikh568-rider');tag=sys.argv[1];n=int(sys.argv[2])
def outer_support(im):
 a=np.array(im,float);rgb=a-a[:,8:9];m=np.linalg.norm(rgb,axis=2)>22
 m|=(a[:,:,2]>a[:,:,0]+8)&(a[:,:,0]<95)&(X>90)&(X<635)&(Y<508)
 m[:,:95]=False;m[:,640:]=False
 return m
def widths(mask):
 xx=mask.argmax(1).astype(float);xr=767-mask[:,::-1].argmax(1)
 return xx,xr
L=control()[1];lx,_=widths(L);b=outer_support(view(n,'left',tag));xx,_=widths(b)
r=dict(average_back_edge_error_px={},reference_and_native_left_edge={})
for a,z in [(85,146),(146,286),(290,390),(391,453)]:
 ys=np.arange(a,z);r['average_back_edge_error_px'][str((a,z))]=round(float(np.abs(xx[ys]-lx[ys]).mean()),2)
for i in [146,240,300,340,380,410,430,440]:r['reference_and_native_left_edge'][i]=[int(lx[i]),int(xx[i])]
(p/f'hero-edge-{n}.json').write_text(json.dumps(r,indent=2)+'\n')
print(r['average_back_edge_error_px'])
