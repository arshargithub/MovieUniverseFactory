from trace_front import *
a=np.array(refs()[0],float);r,g,b=a.transpose(2,0,1);ref=(b>r+4)&(b>g+1)&(r<126)
a=np.array(view(252,'front','sections567'),float);actual=np.linalg.norm(a-a[:,10:11],axis=2)>20
# Below the temples use the cloth/skin boundary, before the loose cloth meets shoulder.
def limits(mask):
    m=mask.copy();m[:,:120]=False;m[:,595:]=False
    rows=np.arange(65,403);limits=[]
    for y in rows:
        xx=np.flatnonzero(m[y]);limits.append([xx.min(),xx.max()])
    return np.array([gaussian_filter1d(s.astype(float),4) for s in np.array(limits).T])
ref[:,:120]=False;ref[:,586:]=False;ref[454:]=False;lab,_=label(ref);ref=lab==(np.bincount(lab.ravel())[1:].argmax()+1)
a=limits(actual);b=limits(ref)
print([(p,a[:,p-65].round(),b[:,p-65].round()) for p in (90,160,255,310,345,375,400)])
np.savez(D/'edge-positions.npz',rows=np.arange(65,403),prior=a,goal=b)
original=Image.open('.runtime/factory-native/sikh552-rider-face-turban-c245-fair565-dress/worn-indigo.png').convert('RGB')
np.savez_compressed(D/'cotton-original.npz',srgb=np.asarray(original))
