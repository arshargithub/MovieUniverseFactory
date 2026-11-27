"""Recover heel-and-toe lift independently of the horizontal swing interval."""
import numpy as np


def sole_lift(take, side, t):
    tracks = take['poses']
    first, last = take['contacts'][side + 'foot']
    count = len(tracks['root'])
    index = float(np.clip(t, 0., 1.)) * (count - 1)
    phase = float(np.clip((index - first) / (last - first), 0., 1.))
    next_first, other_last = take['contacts'][('r' if side == 'l' else 'l') + 'foot']
    # Quiet source samples bracket release and landing, which are distinct
    # from the instants at which the ankle starts and stops changing x.
    rest_before = slice(max(0,first-35),max(1,first-16))
    rest_after = slice(min(count-1,last+20),min(count,last+37))
    heights = []
    for marker in (side+'foot', side+'toes'):
        z = tracks[marker][:,2]
        rest = (1-phase)*np.median(z[rest_before]) + phase*np.median(z[rest_after])
        low = int(index)
        height = z[low] + (index-low)*(z[min(count-1,low+1)]-z[low])
        heights.append(float(height-rest))
    # Between the left landing and right release there is double support.
    # Offset the noisy baseline and ease the foot back into contact on both sides.
    threshold=.005
    height=max(0.,min(heights)-threshold)
    earlier = first < next_first
    transfer = (last+next_first)/2 if earlier else (other_last+first)/2
    # The ankle finishes horizontal travel before the returning sole
    # lands. Locate the actual exchange using both feet and both toes.
    window=np.arange(max(0,int(transfer)-10),min(count,int(transfer)+30))
    loads=[]
    for s in ('l','r'):
        f0,f1=take['contacts'][s+'foot']
        amount=np.clip((window-f0)/(f1-f0),0,1)
        lower=[]
        for marker in (s+'foot',s+'toes'):
            z=tracks[marker][:,2]
            quiet0=np.median(z[max(0,f0-35):max(1,f0-16)])
            quiet1=np.median(z[min(count-1,f1+20):min(count,f1+37)])
            lower.append(z[window]-((1-amount)*quiet0+amount*quiet1))
        loads.append(np.maximum(0.,np.minimum(*lower)-threshold))
    mid=float(window[int(np.argmin(np.maximum(*loads)))])
    begin = first-18 if earlier else mid+1
    end = mid-1 if earlier else last+26
    alpha = np.clip((index-begin)/12,0.,1.) * np.clip((end-index)/12,0.,1.)
    ease = alpha*alpha*(3.-2.*alpha)
    return float(height*ease)
