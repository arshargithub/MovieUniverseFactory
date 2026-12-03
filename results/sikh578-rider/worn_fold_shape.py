"""Keep a gentle drift in the bias folds below the shoulder and a softer hem."""
from bridged_hardware import bridge,np,D,actual_crossings,obstacles,contact
from source_route import smooth
if __name__=='__main__':
    q=np.load(D/'returned-leaf.npz')['released'].astype(float)
    # Smooth spatial deformation, so both faces of a return travel
    # together. A wave attached to the material hangs below the shoulder.
    x,y,z=q.transpose(2,0,1);f=smooth((-z-1.7)/1.0)
    q[:,:,0]+=f*(.049*np.sin(4.0*z+2*x)+.022*np.sin(7.6*z-1.8*x))
    q[:,:,2]+=f*(.033*np.sin(16*x+1.7*z)+.035*np.sin(6.3*x-2.7*z))+.1*f*(x+1.4)
    q[:,:,1]-=f*(.036*np.sin(13*x+1.7*z)+.021*np.cos(19*x-3*z))
    out=bridge(q).astype('f')
    print('self',len(actual_crossings(out)[0]),'wardrobe',[contact(out,b).tolist() for b in obstacles],flush=True)
    np.savez_compressed(D/'wardrobe-dressed-selvage.npz',released=out)
