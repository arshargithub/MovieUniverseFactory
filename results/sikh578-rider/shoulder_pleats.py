"""Pack the yarn against the shoulder instead of spreading it around the buckle."""
from shoulder_chart import Chart
from dressed_sections import D,np,smooth,brentq
from fabric_proof import actual_crossings
from buckle_clearance import contact,obstacles
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import PchipInterpolator
from common_width_dressing import bank

def pack(base):
    chart=Chart(base);q=base.copy()
    i=np.linspace(0,1,31);u=np.linspace(0,1,121)
    prev=base.mean(1)
    for j in range(17,len(q)):
        s=smooth((j-16)/25)
        # Align the narrow gathering above the strap. The cloth can then
        # fall outside the buckle and progressively spread over the chest.
        xmid=np.interp(j,[16,28,42,60,77],[-1.0,-1.13,-1.38,-1.39,-1.39])
        span=np.interp(j,[16,25,36,51,64,77],[.54,.64,.85,1.04,1.16,1.24])
        center=chart.center[j,1:];t=chart.t[j];d=chart.d[j];level=center@t
        edge= .035*np.sin(6*u+.065*j)+smooth((j-52)/25)*(.18*np.cos(2*np.pi*(u-.23))-.38*np.exp(-((u-.13)/.13)**2))
        sc=level+edge
        # Sample the hardware and cloth together on a dense fixed chart;
        # bridge gaps shorter than a finger width across the band.
        xx=np.linspace(xmid-1.2,xmid+1.2,111)
        cc=chart.depth(j,xx,np.full(len(xx),level),np.full(len(xx),center@d+.10))
        cc=np.min(cc[:,None]+.66*abs(xx[:,None]-xx),axis=0)
        cc=gaussian_filter1d(cc,1)
        phase=2.35*u+.09*np.sin(.052*j)+.22
        wave=np.sin(2*np.pi*phase)+.18*np.sin(4*np.pi*phase+.55)
        def section(amplitude):
            x=xmid+span*(u-.5)+amplitude*wave
            # Keep successive returning leaves in definite depth order.
            h=np.interp(x,xx,cc)-.022-.125*u-.024*np.sin(np.pi*u)
            yz=sc[:,None]*t+h[:,None]*d
            p=np.c_[x,yz];a=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
            return np.array([np.interp(i*a[-1],a,p[:,k]) for k in range(3)]).T
        def err(a):return np.linalg.norm(np.diff(section(a),axis=0),axis=1).sum()-2.055
        amp=brentq(err,0,.52) if err(0)<0 else .02
        row=section(amp)
        # The returning outer leaf lies to the camera side of inner plies.
        if np.linalg.norm(row[0]-base[j,-1])<np.linalg.norm(row[0]-base[j,0]):row=row[::-1]
        blend=smooth((j-16)/13)
        q[j]=(1-blend)*base[j]+blend*row
    return q

if __name__=='__main__':
    base=np.load(D/'bent-corner-supported-fall.npz')['released']
    q=pack(base);q,off=bank(q);print('initial hits',len(actual_crossings(q)[0]),[len(contact(q,o)) for o in obstacles],flush=True)
    np.savez_compressed(D/'pleated-shoulder-chart.npz',released=q.astype('f'))
