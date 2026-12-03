"""A continuous riding coat with a crossed front and matching set-in sleeves."""
import math
import numpy as np
from mathutils import Vector

N=72
H=36
ARMS=(('L',18),('R',54))
LO,HI,HALF=22,31,7

def index(i,j):return j*(N+1)+i

def rim(k):
    lo,hi=k-HALF,k+HALF
    return ([(i,LO) for i in range(lo,hi)]+[(hi,j) for j in range(LO,HI)]+
            [(i,HI) for i in range(hi,lo,-1)]+[(lo,j) for j in range(HI,LO,-1)])

def clamp(x):return max(0.,min(1.,x))

def pattern(basis,rig,neck):
    ugrid=np.linspace(0.,1.,H+1)
    th=np.linspace(0,2*math.pi,N+1)
    base=[];faces=[];materials=[]
    for j,u in enumerate(ugrid):
        z=np.interp(u,[0,.22,.45,.62,.82,1],[.91,1.09,1.275,1.395,1.535,1.635])
        rx=np.interp(u,[0,.18,.40,.63,.83,1],[.192,.190,.180,.211,.223,.064])
        ry=np.interp(u,[0,.20,.42,.65,.83,1],[.153,.147,.14,.149,.139,.054])
        cy=np.interp(u,[0,.35,.66,1],[-.034,-.032,-.025,-.018])
        for i,t in enumerate(th):
            signed=(t+math.pi)%(2*math.pi)-math.pi
            fore=math.exp(-(signed/1.10)**2)
            # Offset the front opening toward the opposite hip. Allow 18 mm
            # of overlap; the outer leaf turns back into a broad folded lapel.
            swing=(-1.08+1.44*u)*fore
            seam=t+swing+(-.12 if i<N/2 else .12)*fore
            outer=i>=N/2
            margin=min(t,2*math.pi-t)
            fold_at=.41+.09*math.sin(3*u)
            lapel=math.exp(-((margin-fold_at)/.12)**2) if outer else 0.
            crease=.015*math.exp(-((margin-.10)/.08)**2)-.007*math.exp(-((margin-.24)/.09)**2) if outer else 0
            depth=crease+.017*lapel+(.014*math.exp(-margin/.22) if outer else -.003*math.exp(-margin/.22))
            depth+=.009*(.5+.5*math.cos(13*t+5*u+1.2*math.sin(5*t-2*u)))**3*clamp((1-u)/.18)
            depth+=.006*math.sin(8*t-4*u+.6*math.sin(9*u))
            upper=clamp((u-.12)/.32)*clamp((1-u)/.15)
            for ridge,amplitude,spread in ((.78,.020,.135),(1.17,.014,.12),(-.98,.018,.145),(-1.35,.012,.12)):
                dist=signed-ridge+(1-u)*(.72 if ridge>0 else -.48)
                depth+=upper*amplitude*(math.exp(-(dist/spread)**2)-.40*math.exp(-((dist-.16)/.12)**2))
            crest=.026*math.sin(seam)**2*math.exp(-((u-.81)/.120)**2)
            p=basis@Vector(((rx+depth)*math.sin(seam),cy-(ry+depth)*math.cos(seam),z+crest))
            if u>.84:
                at=clamp((u-.84)/.16)
                p=p.lerp(neck(seam),at*at*(3-2*at))
            base.append(p)
            if i==N or j==H:continue
            if LO<=j<HI and any(abs(i+.5-k)<HALF for _,k in ARMS):continue
            a=index(i,j);faces.append((a,a+1,a+N+2,a+N+1))
            width=.52 if outer else .24
            materials.append(1 if margin<width else 0)
    pts=np.array(base).reshape(H+1,N+1,3)
    shift=np.zeros_like(pts)
    pinned=np.zeros((H+1,N+1),bool)
    pinned[:,[0,-1]]=True;pinned[[0,-1],:]=True
    sleeves=[]
    for side,k in ARMS:
        sign=1 if side=='L' else -1
        sh=rig.pose.bones['upperarm01.'+side].head.copy()
        el=rig.pose.bones['lowerarm01.'+side].head.copy()
        wr=rig.pose.bones['wrist.'+side].head.copy()
        arm=(el-sh).normalized();fore=(wr-el).normalized()
        outward=(basis.to_3x3()@Vector((sign,0,-.12))).normalized()
        root_axis=(arm*.57+outward*.43).normalized()
        up=Vector((0,0,1));up=(up-root_axis*up.dot(root_axis)).normalized()
        back=root_axis.cross(up).normalized()
        if back.y<0:back=-back
        joint=sh+arm*.025
        ring=rim(k);phis=[];root=[]
        for i,j in ring:
            q=(i-k)/HALF*sign
            v=(2*j-LO-HI)/(HI-LO)
            angle=math.atan2(v,q);phis.append(angle)
            pt=joint+back*(.079*math.cos(angle))+up*(.087*math.sin(angle))
            shift[j,i]=np.array(pt)-pts[j,i];pinned[j,i]=True;root.append(index(i,j))
        sleeves.append((side,sh,el,wr,root_axis,up,back,phis,root))
    for _ in range(100):
        avg=shift.copy()
        avg[1:-1,1:-1]=(shift[:-2,1:-1]+shift[2:,1:-1]+shift[1:-1,:-2]+shift[1:-1,2:])*.25
        shift[~pinned]=avg[~pinned]
    verts=[Vector(p) for p in (pts+shift).reshape(-1,3)]
    torso_count=len(verts)
    for side,sh,el,wr,oldaxis,up,back,phis,prev in sleeves:
        shoulder=sh+(el-sh).normalized()*.025
        wrist=wr+(el-wr).normalized()*.006
        middle=el
        arm=(el-shoulder).normalized();fore=(wrist-el).normalized()
        # A rounded sleeve path through the flexing elbow. The inside of
        # the bend compresses without flipping the cross-section.
        for row in range(1,27):
            t=row/25
            if t<=.43:center=shoulder.lerp(el,2*t);axis=arm
            elif t>=.57:center=el.lerp(wrist,2*t-1);axis=fore
            else:
                f=(t-.43)/.14
                a=shoulder.lerp(el,.86);b=el.lerp(wrist,.14)
                center=a*(1-f)**2+2*middle*(1-f)*f+b*f*f
                axis=((el-a)*(1-f)+(b-el)*f).normalized()
            if t>=1:center=wrist+fore*(.007 if row==26 else 0)
            rot=oldaxis.rotation_difference(axis);up=rot@up;back=rot@back;oldaxis=axis
            rad=float(np.interp(t,[0,.17,.33,.47,.58,.72,.90,1,1.045],[.083,.082,.068,.062,.064,.062,.052,.052,.047]))
            nextrow=[]
            for ang in phis:
                dr=.008*math.cos(5*ang+4*t)+.004*math.sin(3*ang-9*t)
                # A standing seam at the top of the sleeve turns down into
                # the arm. The underside continues as a softer stitched join.
                brim=(.35+.65*max(0,math.sin(ang))) * (.013*math.exp(-((t-.065)/.04)**2)-.006*math.exp(-((t-.122)/.034)**2))
                dr+=brim
                pleat=.010*math.sin(57*t+4.2*math.cos(ang)+.7*math.sin(2*ang))*(math.exp(-((t-.51)/.17)**2)+.55*math.exp(-((t-.87)/.12)**2))
                radial=back*math.cos(ang)+up*math.sin(ang)
                nextrow.append(len(verts));verts.append(center+radial*(rad+dr+pleat))
            for h,a in enumerate(prev):
                k=(h+1)%len(prev);faces.append((a,prev[k],nextrow[k],nextrow[h]));materials.append(1 if row>=25 else 0)
            prev=nextrow
    return verts,faces,materials,torso_count
