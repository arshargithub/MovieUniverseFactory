"""Cut a flared, overlapping riding coat over the neutral donor and bind its finish."""
import math
import numpy as np


def layers(bpy,studio,rig,xyz,faces,ids,skinmesh,textile):
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    from mathutils.kdtree import KDTree
    valid=set(ids)
    trunk=[f for f in faces if all(abs(xyz[i,0])<.279 and .74<xyz[i,2]<1.646 for i in f)]
    bvh=BVHTree.FromPolygons(xyz.tolist(),trunk)
    tree=KDTree(len(ids))
    for i in ids:tree.insert(Vector(xyz[i]),i)
    tree.balance()
    mantle=textile(bpy,'Rider | washed dark tobacco',(.080,.050,.030))
    facing=textile(bpy,'Rider | dark placket facing',(.036,.027,.022))
    seam=textile(bpy,'Rider | waxed seam',(.066,.043,.026))
    strap=textile(bpy,'Rider | oiled leather',(.19,.075,.026),True)
    hardware=textile(bpy,'Rider | worn buckle',(.31,.20,.080),True)
    hardware.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.60
    def make(name,points,quads,mat):
        sources=[tree.find(Vector(v))[1] for v in points]
        ob=skinmesh('Riding jacket | '+name,points,quads,sources,mat)
        if not name.startswith(('turned cuff','shoulder seam','sleeve','pressed sleeve')):
            # The vest, lapels and sling must share the same field. Independently
            # finding the nearest skin across an armpit pulls the strap under the sleeve.
            ob.vertex_groups.clear()
            levels=[(.83,'spine05'),(1.02,'spine04'),(1.17,'spine03'),(1.32,'spine02'),(1.49,'spine01')]
            groups=[ob.vertex_groups.new(name=k) for _,k in levels]
            for i,pt in enumerate(points):
                t=np.interp(pt[2],[z for z,_ in levels],range(len(levels)))
                j=int(t);groups[j].add([i],1-(t-j),'REPLACE')
                if t>j:groups[j+1].add([i],t-j,'REPLACE')
        return ob
    def panel(name,grid,mat,closed=False):
        a=np.array(grid);rows,cols=a.shape[:2]
        faces=[(i*cols+j,(i+1)*cols+j,(i+1)*cols+(j+1)%cols,i*cols+(j+1)%cols)
               for i in range(rows-1) for j in range(cols if closed else cols-1)]
        return make(name,a.reshape(-1,3).tolist(),faces,mat)
    # Depth and width are drawn from the body but ease is governed by the cut.
    profile=np.array([[.74,.224,.161], [.85,.229,.159],[.97,.21,.149],[1.09,.197,.141],
                      [1.22,.204,.145],[1.35,.223,.155],[1.45,.226,.151],[1.52,.215,.133],[1.59,.155,.112],[1.625,.09,.092]])
    def point(a,z,ease=0):
        dx,dy=math.sin(a),-math.cos(a);axis=Vector((dx,dy,0))
        center=Vector((0,-.006,z));rx=np.interp(z,profile[:,0],profile[:,1]);ry=np.interp(z,profile[:,0],profile[:,2])
        r=1/math.sqrt((dx/rx)**2+(dy/ry)**2)
        hit=bvh.ray_cast(center,axis,r+.09)[0]
        if hit is not None:r=max(r,(hit-center).length+.017)
        r+=.008+.004*math.sin(11*a+7*z)+.003*math.cos(18*a-5*z)
        r+=.0045*math.sin(21*a+17*z)*math.cos(9*z+2*a)
        r+=.004*math.sin(38*z+3*a)*max(0,1-abs(z-1.06)*4)
        r+=.008*math.cos(8*a-2*z)*max(0,min(1,(1.37-z)/.38))
        return np.array(center+axis*(r+ease))
    angles=np.arange(96)*2*math.pi/96
    grid=[]
    for i in range(44):
        t=i/43
        grid.append([point(a,(.876+.025*math.cos(2*a))*(1-t)+(1.626-.115*math.sin(a)**2)*t) for a in angles])
    panel('overlapping coat skirt and chest',grid,mantle,True)
    def ribbon(name,lo,hi,route,width,ease,mat):
        data=[]
        for t in np.linspace(0,1,55):
            z=(1-t)*lo+t*hi;angle=route(t)
            data.append([point(angle+u*width,z,ease+.002*(1-u*u)) for u in np.linspace(-1,1,6)])
        return panel(name,data,mat)
    ribbon('folded cross-front placket',.906,1.616,lambda t:-.78+1.50*t,.235,.005,facing)
    ribbon('lapping hem seam',.906,1.616,lambda t:-1.01+1.50*t,.015,.012,seam)
    ribbon('underlap',1.24,1.598,lambda t:-.11-.65*t,.105,.006,facing)
    ribbon('bandolier body',.906,1.572,lambda t:.93-1.85*t,.19,.018,strap)
    for j in (-1,1):
        ribbon('bandolier edge '+str(j),.906,1.572,lambda t,j=j:.93-1.85*t+j*.165,.008,.021,seam)
    for z in (1.16,1.40):
        t=(z-.906)/(.666);a=.93-1.85*t
        for dz in (-.016,.016):
            panel('buckle rail',[[point(a+u*.19,z+dz+v,.030) for u in np.linspace(-1,1,9)] for v in (0,.005)],hardware)
        for da in (-.19,.19):
            panel('buckle side',[[point(a+da+u,z+v,.030) for u in (0,.025)] for v in np.linspace(-.016,.021,8)],hardware)
    # Continue the sling around the back to the same shoulder and hip.
    ribbon('slung leather across back',.906,1.566,lambda t:math.pi-.93+1.85*t,.16,.018,strap)
    for z in (1.21,1.24,1.27,1.30,1.33):
        a=.93-1.85*(z-.906)/.666
        panel('raised belt loop',[[point(a+u,z+v,.025+.004*math.cos(v*88)) for u in np.linspace(-.178,.178,10)] for v in (0,.006,.014,.023)],strap)
    # The lower welt traces the real hem in reverse as well as from the front.
    panel('turned lower hem',[[point(a,.876+.025*math.cos(2*a)+v,.0025) for a in angles] for v in (0,.009)],seam,True)
    # Narrow turned cuffs and a shoulder seam make the endpoint of each sleeve legible.
    for side,sign in [('L',1),('R',-1)]:
        bones=rig.data.bones
        shoulder=np.array(bones['upperarm01.'+side].head_local)
        elbow=np.array(bones['lowerarm01.'+side].head_local)
        wrist=np.array(bones['wrist.'+side].head_local)
        def sleeve_band(name,a,b,pct0,pct1,base,mat):
            axis=(b-a)/np.linalg.norm(b-a);v=np.cross(axis,[0,1,0]);v/=np.linalg.norm(v);w=np.cross(axis,v)
            grid=[]
            surface=BVHTree.FromPolygons(xyz.tolist(),[f for f in faces if all(sign*xyz[i,0]>.08 for i in f)])
            for t in np.linspace(pct0,pct1,6):
                center=a+(b-a)*t;row=[]
                for turn in np.arange(40)*2*math.pi/40:
                    ray=math.cos(turn)*v+math.sin(turn)*w
                    h=surface.ray_cast(Vector(center),Vector(ray),.16)[0]
                    rad=.045 if h is None else np.linalg.norm(np.array(h)-center)
                    row.append(center+ray*(rad+base+.0015*math.cos(2*turn)))
                grid.append(row)
            panel(name,grid,mat,True)
        # Overlapping padded sleeve cap, a curved upper sleeve seam and
        # three compressed ridges where the bent lower sleeve meets the cuff.
        sleeve_band('sleeve cap '+side,shoulder,elbow,-.05,.30,.034,mantle)
        for ix,t in enumerate((.62,.71,.775)):
            sleeve_band('pressed sleeve fold '+side+str(ix),elbow,wrist,t,t+.060,.029+(ix%2)*.003,mantle)
        sleeve_band('turned cuff '+side,elbow,wrist,.82,1.028,.026,facing)
        sleeve_band('shoulder seam '+side,shoulder,elbow,.19,.235,.0255,seam)
