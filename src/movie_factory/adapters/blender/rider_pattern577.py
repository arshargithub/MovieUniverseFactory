"""A continuous riding coat with a crossed front and matching set-in sleeves."""
import math
import numpy as np

# Three circumferential samples per narrow fold instead of one pointed ridge.
RES=3
N=72*RES
H=36*RES
ARMS=(('L',18*RES),('R',54*RES))
LO,HI,HALF=22*RES,31*RES,7*RES

def index(i,j):return j*(N+1)+i

def rim(k):
    lo,hi=k-HALF,k+HALF
    return ([(i,LO) for i in range(lo,hi)]+[(hi,j) for j in range(LO,HI)]+
            [(i,HI) for i in range(hi,lo,-1)]+[(lo,j) for j in range(HI,LO,-1)])

def clamp(x):return max(0.,min(1.,x))

def profile(u, x, y):
    """Monotone cubic interpolation through measured torso sections."""
    section=min(len(x)-2,max(0,int(np.searchsorted(x,u)-1)))
    spans=np.diff(x)
    rates=np.diff(y)/spans
    def slope(i):
        if i==0:return rates[0]
        if i==len(y)-1:return rates[-1]
        left,right=rates[i-1:i+1]
        if left*right<=0:return 0.
        a=2*spans[i]+spans[i-1]
        b=2*spans[i-1]+spans[i]
        return (a+b)/(a/left+b/right)
    t=(u-x[section])/spans[section]
    m0,m1=slope(section)*spans[section],slope(section+1)*spans[section]
    return (2*t**3-3*t*t+1)*y[section]+(t**3-2*t*t+t)*m0+(-2*t**3+3*t*t)*y[section+1]+(t**3-t*t)*m1


def pattern(basis,rig,neck):
    from mathutils import Vector
    ugrid=np.linspace(0.,1.,H+1)
    th=np.linspace(0,2*math.pi,N+1)
    base=[];faces=[];materials=[]
    for j,u in enumerate(ugrid):
        z=profile(u,[0,.22,.45,.62,.82,1],[.91,1.09,1.275,1.395,1.535,1.635])
        rx=profile(u,[0,.18,.40,.63,.83,1],[.192,.190,.180,.211,.223,.064])
        ry=profile(u,[0,.20,.42,.65,.83,1],[.153,.147,.14,.149,.139,.054])
        cy=profile(u,[0,.35,.66,1],[-.034,-.032,-.025,-.018])
        for i,t in enumerate(th):
            signed=(t+math.pi)%(2*math.pi)-math.pi
            fore=math.exp(-(signed/1.10)**2)
            # Offset the front opening toward the opposite hip. Allow 18 mm
            # of overlap; the outer leaf turns back into a broad folded lapel.
            swing=(-1.12+1.48*u**2.3)*fore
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
            for ridge,amplitude,spread in ((.57,.020,.134),(.92,.019,.119),(1.28,.013,.111),(-.69,.021,.130),(-1.18,.017,.125)):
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
            width=.26 if outer else .18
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
            pt=joint+back*(.079*math.cos(angle))+up*(.082*math.sin(angle))
            shift[j,i]=np.array(pt)-pts[j,i];pinned[j,i]=True;root.append(index(i,j))
        sleeves.append((side,sh,el,wr,root_axis,up,back,phis,root))
    for _ in range(100*RES**2):
        avg=shift.copy()
        avg[1:-1,1:-1]=(shift[:-2,1:-1]+shift[2:,1:-1]+shift[1:-1,:-2]+shift[1:-1,2:])*.25
        shift[~pinned]=avg[~pinned]
    verts=[Vector(p) for p in (pts+shift).reshape(-1,3)]
    # Fold the outer front back on itself and stitch its return to the main
    # sheet. Both base and return use the same posed garment coordinates.
    # The wider fold at the chest tapers to the waist and the neck attachment.
    start=len(verts)
    folds=7
    for j,u in enumerate(ugrid):
        width=RES*(2.25+1.85*math.sin(math.pi*u)**.7)
        for k in range(folds+1):
            t=k/folds
            lookup=N-width*t
            col=int(lookup);after=min(N,col+1)
            surface=verts[index(col,j)].lerp(verts[index(after,j)],lookup-col)
            across=verts[index(min(N,col+1),j)]-verts[index(max(0,col-1),j)]
            along=verts[index(col,min(H,j+1))]-verts[index(col,max(0,j-1))]
            n=across.cross(along).normalized()
            taper=.20+.80*min(1,u*13,(1-u)*13)
            lift=.002+.010*math.sin(math.pi*t)*taper+.005*math.exp(-((t-.78)/.15)**2)*taper
            verts.append(surface+n*lift)
        if j==0:continue
        prev=start+(j-1)*(folds+1);now=start+j*(folds+1)
        for k in range(folds):
            faces.append((prev+k,now+k,now+k+1,prev+k+1))
            materials.append(2 if k==5 else 1)
        faces.append((index(N,j-1),index(N,j),now,prev));materials.append(1)
    torso_count=len(verts)
    for side,sh,el,wr,oldaxis,up,back,phis,prev in sleeves:
        shoulder=sh+(el-sh).normalized()*.025
        wrist=wr+(el-wr).normalized()*.006
        middle=el
        arm=(el-shoulder).normalized();fore=(wrist-el).normalized()
        # A rounded sleeve path through the flexing elbow. The inside of
        # the bend compresses without flipping the cross-section.
        steps=[.018,.038,.058,.078,.098]+list(np.linspace(.12,1,55))+[1.035]
        # Keep a narrow second leaf on the outer shoulder. Its free edge
        # follows the sleeve itself through the reach. Its underside returns
        # onto the sleeve instead of bridging across an exposed armhole.
        root=list(prev)
        sleeve_rings=[]
        inside=(fore-arm).normalized()
        for row,t in enumerate(steps,1):
            if t<=.43:center=shoulder.lerp(el,2*t);axis=arm
            elif t>=.57:center=el.lerp(wrist,2*t-1);axis=fore
            else:
                f=(t-.43)/.14
                a=shoulder.lerp(el,.86);b=el.lerp(wrist,.14)
                center=a*(1-f)**2+2*middle*(1-f)*f+b*f*f
                axis=((el-a)*(1-f)+(b-el)*f).normalized()
            if t>=1:center=wrist+fore*(.007 if t>1 else 0)
            rot=oldaxis.rotation_difference(axis);up=rot@up;back=rot@back;oldaxis=axis
            rad=float(np.interp(t,[0,.17,.33,.47,.58,.72,.90,1,1.045],[.083,.082,.068,.062,.064,.062,.052,.052,.047]))
            nextrow=[]
            for ang in phis:
                dr=.0047*math.cos(5*ang+3*t)+.003*math.sin(3*ang-7*t)
                # A standing seam at the top of the sleeve turns down into
                # the arm. The underside continues as a softer stitched join.
                brim=(.35+.65*max(0,math.sin(ang))) * (.006*math.exp(-((t-.065)/.04)**2)-.006*math.exp(-((t-.122)/.034)**2))
                dr+=brim
                pleat=.010*math.sin(57*t+4.2*math.cos(ang)+.7*math.sin(2*ang))*(math.exp(-((t-.51)/.17)**2)+.55*math.exp(-((t-.87)/.12)**2))
                radial=back*math.cos(ang)+up*math.sin(ang)
                # Bias the snap folds into the concave elbow. Longer folds
                # radiate into the neighboring cloth. They become shallow on
                # the extended side, without producing a rigid uniform tube.
                squeeze=.18+.82*max(0.,radial.dot(inside))
                pleat*=squeeze
                for low,tilt,width,amp in ((.37,.075,.026,.013),(.58,-.115,.028,.016),(.76,.065,.032,.010),(.89,-.060,.027,.010)):
                    pos=low+tilt*math.cos(ang+.4)+.015*math.sin(2*ang)
                    pleat+=amp*(.38+.62*squeeze)*(math.exp(-((t-pos)/width)**2)-.64*math.exp(-((t-pos-.046)/(width*1.18))**2))
                slack=.008*(math.sin(math.pi*min(t,1))**.8)
                down=Vector((0,0,-1));gravity=down-axis*down.dot(axis)
                point=center+radial*(rad+dr+pleat)+gravity*slack*(1+.5*radial.dot(gravity))
                nextrow.append(len(verts));verts.append(point)
            for h,a in enumerate(prev):
                k=(h+1)%len(prev);faces.append((a,prev[k],nextrow[k],nextrow[h]));materials.append(1 if t>=.984 else (2 if .071<t<=.077 and math.sin(phis[h])>-.4 else 0))
            if t<=.27:sleeve_rings.append((t,nextrow))
            prev=nextrow
        # Bias-cut shoulder flap. The hem hangs longer toward the outer
        # upper arm. Its underside is fully seated on the garment beneath.
        last=root
        for frac,offset in ((.15,.004),(.47,.007),(.72,.009),(.88,.010),(1.,.010),(1.02,.003)):
            ring=[]
            for h,ang in enumerate(phis):
                end=.128+.065*math.sin(ang)+.036*math.cos(2*ang+.72)+.016*math.cos(3*ang-.30)
                depth=max(.019,end*frac)
                rows=[(0,root),*sleeve_rings]
                row=next(i for i in range(1,len(rows)) if rows[i][0]>=depth)
                t0,r0=rows[row-1];t1,r1=rows[row]
                surface=verts[r0[h]].lerp(verts[r1[h]],(depth-t0)/(t1-t0))
                center=shoulder.lerp(el,2*depth)
                n=(surface-center).normalized()
                # Long flutes run out of the shoulder and collapse into an
                # irregular hem. The cut falls nearer the body at its ends.
                phase=3*ang+1.2*frac+(.7 if side=='R' else 0)
                flute=(.010*math.cos(phase)+.005*math.cos(2*phase-.62))*math.sin(math.pi*min(1.,frac))**.75
                offset_local=offset*(.23+.45*(.5+.5*math.cos(phase)))
                ring.append(len(verts));verts.append(surface+n*(offset_local+flute))
            for h,a in enumerate(last):
                k=(h+1)%len(last);faces.append((a,last[k],ring[k],ring[h]))
                materials.append(0 if frac<=1 else 2)
            last=ring
    return verts,faces,materials,torso_count
