from trace_front import *
def profiles(im,ref):
    a=np.array(im,float);red,green,blue=a.transpose(2,0,1)
    mask=(blue>red+3)&(blue>green+1)&(red<144)
    if not ref:mask&=np.linalg.norm(a-a[:,10:11],axis=2)>17
    mask[:,0:120]=False;mask[:,590:]=False;mask[477:]=False
    labs,_=label(mask);mask=labs==(np.bincount(labs.ravel())[1:].argmax()+1)
    data=[]
    for left,right in [(122,302),(466,575)]:
        chart=[]
        for y in range(282,471):
            cols=np.flatnonzero(mask[y,left:right])+left
            if len(cols)<2:continue
            if chart and y>chart[-1][0]+2:break
            chart.append([y,cols[0],cols[-1]])
        a=np.array(chart,float);a[:,1:]=gaussian_filter1d(a[:,1:],3,axis=0)
        data.append(a)
    return data
if __name__=='__main__':
    dest=profiles(refs()[0],True);actual=profiles(view(257,'front','draped567'),False)
    paths={}
    for sign,a,b in zip(['l','r'],actual,dest):
        # The stronger fitting starts below the temple. The tip is its own landmark.
        y=a[:,0];v=y+(b[-1,0]-a[-1,0])*np.clip((y-337)/(a[-1,0]-337),0,1)**1.2
        paths[sign]=np.column_stack([y,v,a[:,1:],np.interp(v,b[:,0],b[:,1]),np.interp(v,b[:,0],b[:,2])])
        print(sign,'tips native, target',a[-1],b[-1])
    np.savez(D/'temple-guides.npz',**paths)
