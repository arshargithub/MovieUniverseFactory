"""Check preserved regions in the same native cameras and compare the lower silhouette."""
from overlay import *
import sys
cycle,slug=int(sys.argv[1]),sys.argv[2]
views=('front','profile','left','right','reveal')
report={}
for view in views:
    f=lambda n,s: np.array(native(n,s,view)).astype(float)
    old,new=f(166,'skinroots166'),f(cycle,slug)
    delta=abs(old-new).mean(2)
    report[view]={'upper_frame_mean_channel_change_0_to_255':float(delta[:400].mean()),
                  'overall_mean_channel_change_0_to_255':float(delta.mean())}
    if view=='front':
        report[view]['moustache_region_mean_change']=float(delta[422:463,309:457].mean())
        def extent(p):
            dark=(p[:,:,0]<75)&(p[:,:,1]<75)&(p[:,:,2]<65)
            return int(np.where((dark[:,315:451].sum(1)>10)&(np.arange(len(p))>600))[0][-1])
        report[view]['central_bottom_px']={'C166':extent(old),'candidate':extent(new)}
(D/f'preservation-{cycle}.json').write_text(json.dumps(report,indent=2)+'\n')
