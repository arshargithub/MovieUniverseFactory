"""Fit the credited MPFB shirt to the native body and drape the two chest layers on it."""
from pathlib import Path
import math
import numpy as np


def fit(bpy,root,rig,body,xyz,skinmesh,textile,check):
    from mathutils import Vector,geometry
    from mathutils.bvhtree import BVHTree
    from mathutils.kdtree import KDTree
    base=root/'.runtime/art-direction/sikh576-jacket/boho-top'
    meshfile=base/'mens_boho_top1elv.obj';binding=base/'elvs_male_boho_top1.mhclo'
    check(meshfile,'222fa6598f2fec825b553e2e5eb16bf106ea659412c84a78db0b88a46afad98a')
    check(binding,'1563560334c31135992ff0d4cadb605de6583b8762f8657eeead75fa9c50d90d')
    points=[];fac=[];refs=[]
    for line in binding.read_text().split('verts 0\n')[1].splitlines():
        if not line.strip():continue
        row=list(map(float,line.split()));ids=np.asarray(row[:3],int);w=np.array(row[3:6]);w=w/w.sum()
        delta=np.array([row[6],-row[8],row[7]])*.10
        points.append(xyz[ids].T@w+delta);refs.append((ids,w))
    for line in meshfile.read_text().splitlines():
        if line.startswith('f '):fac.append([int(v.split('/')[0])-1 for v in line.split()[1:]])
    pts=np.array(points);sources=[ids[np.argmax(w)] for ids,w in refs]
    if not 1000<len(pts)<7000 or max(map(max,fac))!=len(pts)-1:raise ValueError('BOHO576_TOPOLOGY')
    # Low, irregular folds belong to the cloth surface itself so the forearm
    # can rotate without opening a seam beneath a decorative sleeve piece.
    for side in ('R','L'):
        shoulder=np.array(rig.data.bones['upperarm01.'+side].head_local)
        elbow=np.array(rig.data.bones['lowerarm01.'+side].head_local)
        wrist=np.array(rig.data.bones['wrist.'+side].head_local)
        axis=wrist-elbow;length=np.linalg.norm(axis);axis/=length
        t=(pts-elbow)@axis;radial=pts-(elbow+t[:,None]*axis)
        radius=np.linalg.norm(radial,axis=1)
        envelope=np.exp(-((t-.023)/.085)**2)+.7*np.exp(-((t-length+.06)/.065)**2)
        profile=(.0045*np.sin(104*t+21*radial[:,1])+.003*np.sin(68*t-25*radial[:,2]))
        mask=(radius>.022)&(radius<.11)&(t>-.12)&(t<length+.04)
        pts[mask]+=radial[mask]/radius[mask,None]*(profile*envelope)[mask,None]
        upper=elbow-shoulder;upper/=np.linalg.norm(upper)
        dist=(pts-shoulder)@upper
        v=pts-(shoulder+dist[:,None]*upper)
        rr=np.linalg.norm(v,axis=1)
        vol=np.exp(-((dist-.115)/.14)**2)*(.019+.007*np.cos(35*dist+21*v[:,2]))
        region=(rr>.022)&(rr<.13)&(dist>-.05)&(dist<.25)
        pts[region]+=v[region]/rr[region,None]*vol[region,None]
    cloth=textile(bpy,'Rider | beat-up umber twill',(.092,.062,.037))
    panel=textile(bpy,'Rider | charcoal wrap facing',(.040,.030,.022))
    welt=textile(bpy,'Rider | folded hem',(.125,.087,.052))
    leather=textile(bpy,'Rider | worked saddle brown',(.200,.078,.025),True)
    stitch=textile(bpy,'Rider | saddle stitch',(.205,.128,.068),True)
    brass=textile(bpy,'Rider | buckle brass',(.32,.18,.061),True)
    brass.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.72
    ob=skinmesh('Riding jacket | Elvaerwyn fitted continuous body and sleeves',pts.tolist(),fac,sources,cloth)
    ob['asset_credit']='Male Boho Top 1 by Elvaerwyn (CC BY), fitted and recolored for The Martials.'
    def set_weights(obj,weights):
        obj.vertex_groups.clear();groups={}
        for i,row in enumerate(weights):
            w={k:v for k,v in row.items() if v>.0001};total=sum(w.values())
            for k,v in w.items():
                if k not in groups:groups[k]=obj.vertex_groups.new(name=k)
                groups[k].add([i],v/total,'REPLACE')
    def merged(rows):
        weights={}
        for row,k in rows:
            for name,w in row.items():weights[name]=weights.get(name,0.)+k*w
        return weights
    native_weights={}
    for i in set(int(i) for ids,_ in refs for i in ids):
        native_weights[i]={body.vertex_groups[g.group].name:g.weight for g in body.data.vertices[i].groups if body.vertex_groups[g.group].name in rig.pose.bones}
    wt=[merged((native_weights[int(i)],max(0.,k)) for i,k in zip(ids,w)) for ids,w in refs]
    set_weights(ob,wt)
    # Regularize the donor's garment weights across coarse guide triangles.
    sub=ob.modifiers.new('Continuous cotton surface','SUBSURF');sub.levels=1;sub.render_levels=1
    solid=ob.modifiers.new('Cotton hem thickness','SOLIDIFY');solid.thickness=.0025;solid.offset=-1
    ob.data.calc_loop_triangles();tri=[tuple(t.vertices) for t in ob.data.loop_triangles]
    tree=BVHTree.FromPolygons(pts.tolist(),tri,all_triangles=True)
    def on_surface(p,direction,raise_by):
        v=Vector(p);n=Vector(direction).normalized()
        hit,normal,index,_=tree.ray_cast(v+n*.085,-n,.24)
        if hit is None:hit,normal,index,_=tree.find_nearest(v)
        if normal.dot(n)<0:normal=-normal
        ix=tri[index]
        a,b,c=[Vector(pts[i]) for i in ix]
        bary=geometry.barycentric_transform(hit,a,b,c,Vector((1,0,0)),Vector((0,1,0)),Vector((0,0,1)))
        return hit+normal*raise_by,merged((wt[i],k) for i,k in zip(ix,bary))
    def strip(name,rows,mat,wrap=False):
        m=len(rows);n=len(rows[0])
        faces=[(i*n+j,((i+1)%m)*n+j,((i+1)%m)*n+j+1,i*n+j+1) for i in range(m if wrap else m-1) for j in range(n-1)]
        coords=[tuple(v) for r in rows for v,_ in r];weights=[w for r in rows for _,w in r]
        o=skinmesh('Riding jacket | '+name,coords,faces,[sources[0]]*len(coords),mat);set_weights(o,weights)
        s=o.modifiers.new('Turned thickness','SOLIDIFY');s.thickness=.002;s.offset=-1
        return o
    # The leather is a single loop. The same point and skin field underlies the
    # leather, edge stitches and buckle so a turned shoulder cannot split them.
    path=np.array([[-.145,-.015,1.575],[-.143,-.108,1.47],[-.080,-.154,1.35],[.040,-.168,1.18],[.138,-.102,1.022],[.192,.012,1.00],[.143,.107,1.025],[.032,.132,1.18],[-.087,.128,1.36],[-.145,.092,1.48],[-.145,.033,1.56]])
    norms=np.array([[0,0,1],[0,-.92,.35],[0,-1,0],[0,-1,0],[.55,-.82,0],[1,0,0],[.5,.84,0],[0,1,0],[0,1,0],[0,.93,.38],[0,.40,.92]])
    def sling(t,u,h):
        t=t%len(path);i=int(t);s=t-i;j=(i+1)%len(path)
        p=path[i]*(1-s)+path[j]*s;n=norms[i]*(1-s)+norms[j]*s
        tangent=path[j]-path[i];width=np.cross(tangent,n);width/=np.linalg.norm(width)
        return on_surface(p+u*width,n,h+max(0.,-n[1])*.027)
    def belt_segment(n,times,offsets,h,mat,closed=False):
        return strip(n,[[sling(t,u,h) for u in offsets] for t in times],mat,closed)
    times=np.linspace(0,len(path),132,endpoint=False)
    belt_segment('continuous shoulder sling',times,np.linspace(-.041,.041,9),.009,leather,True)
    for side in (-1,1):
        belt_segment('bound sling edge',times,np.linspace(side*.028-.0012,side*.028+.0012,2),.011,stitch,True)
    for t in (1.65,2.62,2.97):
        for dt in (-.082,.082):belt_segment('buckle rail',np.linspace(t+dt-.012,t+dt+.012,3),np.linspace(-.039,.039,10),.014,brass)
        for u in (-.037,.037):belt_segment('buckle side',np.linspace(t-.092,t+.092,9),[u-.002,u+.002],.014,brass)
    # Build a folded wrap from the full chest width. Sample the FRONT skin
    # envelope as a fallback at the open-V donor neckline.
    bodytree=BVHTree.FromPolygons(xyz.tolist(),[f for f in __import__('json').loads((root/'results/sikh575-body/body-faces.json').read_text()) if all(abs(xyz[i,0])<.30 and .83<xyz[i,2]<1.66 for i in f)])
    def front(x,z,h):
        a=Vector((x,-.5,z));v=Vector((0,1,0))
        hits=[b.ray_cast(a,v,.63)[0] for b in (tree,bodytree)]
        hits=[p.y for p in hits if p is not None]
        y=min(hits) if hits else -.054
        loc,weight=on_surface((x,y,z),(0,-1,0),0)
        return Vector((x,y-h,z)),weight
    for sign,zmin in ((-1,1.15),(1,.935)):
        rows=[]
        for t in np.linspace(0,1,68):
            z=zmin+(1.573-zmin)*t
            near=-.15+(t**1.27)*.265 if sign==1 else -.058+.140*t
            outer=.18+.018*math.sin(math.pi*t)-.015*t**5
            row=[]
            for u in np.linspace(0,1,34):
                x=sign*(near*(1-u)+outer*u)
                f=.005*math.sin(18*u+4*t)+.003*math.cos(27*u-6*t)
                row.append(front(x,z,(.010 if sign<0 else .018)+f+.006*math.exp(-((u-.065)/.055)**2)))
            rows.append(row)
        strip('overlapping wrapped coat front '+str(sign),rows,cloth if sign>0 else panel)
        edge=[[r[j] for j in (0,1,2)] for r in rows]
        strip('rolled selvage '+str(sign),[[(pt+Vector((0,-.002,0)),wt) for pt,wt in r] for r in edge],panel)
    # The strap sits on the wrap. Treat its small visible loops as costume hardware.
    for j,t in enumerate((1.91,2.08,2.25,2.42)):
        strips=[]
        for dt in np.linspace(-.051,.051,8):
            band=[]
            for u in np.linspace(-.028,.028,12):
                point,weights=sling(t+dt,u,.039+.010*(1-(u/.029)**2))
                band.append((point,weights))
            strips.append(band)
        strip('raised cartridge loop '+str(j),strips,leather)
        belt_segment('aged brass trim',np.linspace(t-.052,t-.036,3),np.linspace(-.029,.029,9),.048,brass)
    return dict(source='Elvaerwyn male boho top 1',vertices=len(pts),faces=len(fac),sling='closed 132-row surface binding',wrapped_front=True)
