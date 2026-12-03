"""Construct all visible layers on the same closed, skinned tunic surface."""
import math
from collections import Counter,defaultdict
import numpy as np


def finish(bpy,rig,body,xyz,points,faces,refs,skinmesh,textile,root,posed=False):
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    import json
    points=list(map(np.array,points))
    def blend(rows):
        w={}
        for weights,t in rows:
            for k,v in weights.items():w[k]=w.get(k,0)+t*v
        w={k:v for k,v in w.items() if v>.0001};total=sum(w.values())
        return {k:v/total for k,v in w.items()}
    donor={}
    for i in {int(i) for ids,_ in refs for i in ids}:
        row={}
        for g in body.data.vertices[i].groups:
            k=body.vertex_groups[g.group].name
            if k not in rig.pose.bones:continue
            if k.startswith(('finger','wrist','metacarpal')):k='lowerarm02.'+k.split('.')[-1]
            row[k]=row.get(k,0)+g.weight
        donor[i]=row
    weights=[blend((donor[int(i)],max(t,0)) for i,t in zip(ids,w)) for ids,w in refs]
    if posed:
        # The donor's nearest-body binding brings arm twist into the trapezius.
        # Grade rotation out of the shoulder cap before it reaches the neck.
        for i,(x,y,z) in enumerate(points):
            if z<1.38 or abs(x)>.31:continue
            t=float(np.clip((abs(x)-.106)/.167,0,1))
            t=t*t*(3-2*t)
            shoulder='shoulder01.'+('L' if x>0 else 'R')
            row=weights[i].copy()
            mobile=[k for k in row if k.startswith(('upperarm','lowerarm','wrist'))]
            hold=sum(row[key] for key in mobile)*(1-t)
            for key in mobile:row[key]*=t
            row[shoulder]=row.get(shoulder,0)+hold
            weights[i]=row
    basefaces=json.loads((root/'results/sikh575-body/body-faces.json').read_text())
    head=BVHTree.FromPolygons(xyz.tolist(),[f for f in basefaces if all(abs(xyz[i,0])<.27 and 1.47<xyz[i,2]<1.72 for i in f)])
    edges=Counter(tuple(sorted((f[i-1],v))) for f in faces for i,v in enumerate(f))
    graph=defaultdict(list)
    for (a,b),count in edges.items():
        if count==1:graph[a].append(b);graph[b].append(a)
    # Follow and stitch the actual donor neckline. This closes its deep V down
    # to a cut opening at the base of the neck. The boundary shares vertices.
    remaining=set(graph)
    neckline=[]
    while remaining:
        start=next(iter(remaining));loop=[start];previous=-1;cur=start
        for _ in range(len(graph)):
            candidates=[x for x in graph[cur] if x!=previous]
            if not candidates:break
            nxt=candidates[0]
            if nxt==start or nxt in loop:break
            loop.append(nxt);previous,cur=cur,nxt
        remaining.difference_update(loop)
        if len(loop)!=56:continue
        if posed:
            neckline=loop
            continue
        # Equal arc order prevents a crease when both sides of the front V
        # point in the same radial direction.
        a=np.unwrap([math.atan2(points[i][0],-(points[i][1]+.006)) for i in loop])
        if abs(a[-1]-a[0])<4:raise ValueError('SHIRT_NECK_ORDER')
        angles=a[0]+np.sign(a[-1]-a[0])*np.arange(len(loop))*math.tau/len(loop)
        prev=loop
        for step in range(1,7):
            t=step/6;row=[]
            for i,turn in zip(loop,angles):
                sn,cs=math.sin(turn),math.cos(turn);direction=Vector((sn,-cs,0))
                z=1.632-.050*max(0.,cs)**1.5
                c=Vector((0,-.014,z));hit=head.ray_cast(c+direction*.19,-direction,.24)[0]
                radius=.073 if hit is None else max(.052,min(.128,(hit-c).dot(direction)))
                end=np.array(c+direction*(radius+.007))
                at=(1-t)*points[i]+t*end+np.array(direction)*.003*math.sin(t*math.pi)
                row.append(len(points));points.append(at);weights.append(blend([(weights[i],1-t),({'spine01':.74,'neck01':.26},t)]))
            for j in range(len(row)):faces.append([prev[j-1],prev[j],row[j],row[j-1]])
            prev=row
    # Store common tessellation and interpolated skin influences for the cloth
    # and each overlay. Offsets can now differ by millimetres without floating.
    triangles=[(f[0],f[j],f[j+1]) for f in faces for j in range(1,len(f)-1)]
    for _ in range(2):
        cache={};next_faces=[]
        def mid(a,b):
            edge=tuple(sorted((a,b)))
            if edge not in cache:
                cache[edge]=len(points);points.append((points[a]+points[b])*.5);weights.append(blend([(weights[a],.5),(weights[b],.5)]))
            return cache[edge]
        for a,b,c in triangles:
            x,y,z=mid(a,b),mid(b,c),mid(c,a)
            next_faces.extend(((a,x,z),(x,b,y),(z,y,c),(x,y,z)))
        if posed:
            # Keep the complete curved seam, including both subdivision levels.
            neckline=[v for i,b in enumerate(neckline) for v in (b,mid(b,neckline[(i+1)%len(neckline)]))]
        triangles=next_faces
    p=np.array(points);tri=np.array(triangles)
    def normals(pts):
        n=np.zeros_like(pts);raw=np.cross(pts[tri[:,1]]-pts[tri[:,0]],pts[tri[:,2]]-pts[tri[:,0]])
        for c in range(3):np.add.at(n,tri[:,c],raw)
        n/=np.maximum(1.e-9,np.linalg.norm(n,axis=1))[:,None]
        # Orient each connected part, including the new neckline.
        radial=pts-np.column_stack((np.zeros(len(pts)),np.zeros(len(pts)),pts[:,2]))
        flip=np.sum(n*radial,axis=1)<0
        n[flip]*=-1
        return n
    n=normals(p)
    x,y,z=p.T;ax=np.abs(x)
    shoulder=np.exp(-((ax-.225)/.09)**2-((z-1.46)/.12)**2)
    elbow=np.exp(-((ax-.396)/.074)**2-((z-1.30)/.13)**2)
    chest=(np.clip((.255-ax)/.07,0,1)*np.clip((1.61-z)/.12,0,1))
    fold=.007*chest*np.cos(45*x+9*z)*np.sin(13*z+7*y)+.005*elbow*np.sin(95*z+36*x+15*y)
    if posed:
        # A folded shoulder is continuous with the sleeve. Work the shallow
        # creases into the cloth itself and diminish them into the chest.
        sleeve_fold=np.exp(-((ax-.255)/.12)**2-((z-1.49)/.095)**2)
        crest=(z+.42*ax-1.555)
        fold+=sleeve_fold*(.007*np.exp(-(crest/.015)**2)-.006*np.exp(-((crest-.022)/.012)**2))
        # Lower armhole / crossed torso folds give the coat some breadth at
        # the sleeve head and softer vertical breaks at its front and waist.
        front=np.clip((-y-.035)/.055,0,1);zone=np.clip((.255-ax)/.06,0,1)*front
        inner=x-(-.118+.55*(z-1.17))
        fold+=zone*(.012*np.cos(53*x-20*z+4*np.sin(4*z))+.006*np.cos(81*x+29*z))*np.clip((1.61-z)/.08,0,1)
        fold+=zone*(.007*np.exp(-((inner-.004)/.017)**2)+.009*np.sin(46*x-19*z)*np.exp(-((z-1.27)/.21)**2))
        p[:,0]+=.016*np.sign(x)*np.exp(-((ax-.213)/.095)**2-((z-1.48)/.13)**2)
    if posed:
        # Cut a generously crossed neck and lapel into the same sheet. Across
        # the chest it changes direction toward the opposite hip.
        front=np.clip((-y+.005)/.06,0,1)*np.exp(-(x/.17)**4)
        mid=np.interp(z,[1.05,1.26,1.36,1.48,1.56,1.64],[-.11,-.11,-.085,-.045,0,0])
        widen=np.exp(-((z-1.47)/.12)**2)
        p[:,0]+=front*(mid+.024*np.tanh(x/.016)*widen)
    p+=n*(fold+.007*shoulder)[:,None];n=normals(p);x,y,z=p.T
    def mat(label,rgb,leather=False):return textile(bpy,'Rider | '+label,rgb,leather)
    cloth=mat('washed tobacco canvas',(.093,.062,.040))
    lapel=mat('deep umber folded canvas',(.054,.040,.030));lining=mat('lapel welt',(.104,.076,.053))
    harness=mat('chestnut bandolier',(.172,.067,.027),True);edge=mat('worn leather edge',(.215,.116,.057),True)
    pouch=mat('dark loops',(.102,.045,.019),True)
    brass=mat('antiqued brass',(.29,.152,.043),True);brass.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.68
    def mesh(name,verts,polys,w,material):
        o=skinmesh('Riding jacket | '+name,verts,polys,[int(refs[0][0][0])]*len(verts),material)
        o.vertex_groups.clear();groups={}
        for i,row in enumerate(w):
            for k,v in row.items():
                if k not in groups:groups[k]=o.vertex_groups.new(name=k)
                groups[k].add([i],v,'REPLACE')
        return o
    coat=mesh('Elvaerwyn riding coat',p.tolist(),triangles,weights,cloth)
    coat['asset_credit']='Male Boho Top 1 by Elvaerwyn (CC BY), fitted, modified and recolored.'
    m=coat.modifiers.new('Turned opening','SOLIDIFY');m.thickness=.002;m.offset=-1
    # Clip triangles against signed distances. Every new edge vertex interpolates
    # the exact donor triangle and its weights. Shared edge vertices are welded.
    def overlay(name,field,h,material):
        h=np.broadcast_to(h,(len(p),));vertices=[];polys=[];w=[];cache={}
        def idx(a,b,t):
            key=(a,) if a==b else tuple(sorted((a,b)))
            if key not in cache:
                cache[key]=len(vertices)
                vertex=(1-t)*(p[a]+n[a]*h[a])+t*(p[b]+n[b]*h[b])
                vertices.append(tuple(vertex))
                w.append(weights[a] if a==b else blend([(weights[a],1-t),(weights[b],t)]))
            return cache[key]
        for poly in tri[np.any(field[tri]>=0,axis=1)]:
            face=[]
            for j,b in enumerate(poly):
                a=poly[j-1];fa,fb=field[a],field[b]
                if (fa>=0)!=(fb>=0):face.append(idx(a,b,fa/(fa-fb)))
                if fb>=0:face.append(idx(b,b,0))
            if len(set(face))>=3:polys.append(face)
        if not polys:return
        o=mesh(name,vertices,polys,w,material)
        thickness=o.modifiers.new('Fold thickness','SOLIDIFY');thickness.thickness=.0015;thickness.offset=-1
    def within(*limits):return np.minimum.reduce(np.broadcast_arrays(*limits))
    inner=x-(-.116+.53*(z-1.18))
    fore=(-y+.012)
    overlap=within(inner,.213-x,fore,z-.985,1.64-z)
    if posed:
        # Construct the outer wrap and shoulder fold on the continuous coat.
        # Independent patches of shell over the clavicle separate at the far ear.
        cloth_ids=[cloth,lapel,lining]
        for material in cloth_ids[1:]:coat.data.materials.append(material)
        for poly,triangle in zip(coat.data.polygons,tri):
            sx,sy,sz=p[triangle].mean(axis=0)
            distance=sx-(-.118+.55*(sz-1.17))
            if sy<-.012 and .965<sz<1.62:
                if -.115<distance<.003:poly.material_index=1
                if .003<distance<.009:poly.material_index=2
        coat['neck_indices']=neckline
        if len(neckline)!=224:raise ValueError('DRAPE577_NECK')
        return dict(source='Elvaerwyn male boho top 1',vertices=len(p),faces=len(tri),neck='continuous collar sewn in posed space',sling='constant width separate leather')
    overlay('crossed outer front',overlap,.0045+.004*np.exp(-(inner/.013)**2),cloth)
    facing=within(inner,.058-inner,fore,z-.985,1.64-z)
    overlay('soft diagonal facing',facing,.009+.005*np.exp(-((inner-.014)/.009)**2),lapel)
    lower=-x-.47*(z-1.48)
    overlay('fold beneath crossover',within(lower,.040-lower,-inner,fore,z-1.32,1.64-z),.005,lapel)
    # A cap made from the sleeve itself preserves the armpit beneath the step.
    cap=within(ax-.101,.302-ax,z-(1.53-.42*ax),1.604-z)
    overlay('layered shoulder yoke',cap,.008+.003*np.cos(44*x+16*z),cloth)
    stripe=x+.46*(z-1.31)
    limits=within(.231-ax,z-.902,1.652-z)
    band=within(.039-np.abs(stripe),limits)
    overlay('one continuous leather bandolier',band,.014,harness)
    for sign in (-1,1):overlay('sling selvage',within(.0015-np.abs(stripe-sign*.034),limits),.016,edge)
    for level in [1.24,1.28,1.32,1.36]:
        span=.013-np.abs(z-level)
        lip=within(.035-np.abs(stripe),span,fore)
        overlay('raised leather loop',lip,.017+.006*np.clip(span/.009,0,1),pouch)
        overlay('aged brass fitting',within(.0026-np.abs(z-level-.010),.034-np.abs(stripe),fore),.022,brass)
    for level in [1.185,1.434]:
        rect=np.maximum(np.abs(stripe)/.039,np.abs(z-level)/.018)
        overlay('rectangular belt buckle',within(.103-np.abs(rect-.92),fore),.020,brass)
    return dict(source='Elvaerwyn male boho top 1',vertices=len(p),faces=len(tri),sling='leather and hardware clipped from shared garment skin',neck='joined to the original 56-vertex neckline')
