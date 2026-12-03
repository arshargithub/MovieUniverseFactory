"""Cut a sleeveless outer wrap over the posed inner tunic.

Each front and back quarter shares its side edge below and above the
armhole. Between those points the cut recedes toward chest and back.
The sleeve is only part of the undergarment.
"""
import numpy as np


def side_opening(level):
    """Horizontal cut-away on either side of the arm root, in turns."""
    heights=[0,.45,.47,.53,.61,.70,.80,.862,.90,.94,1]
    breadth=[0,0,.026,.076,.112,.123,.120,.111,.077,0,0]
    return np.interp(level,heights,breadth)


def outer_wrap(p, inner):
    from mathutils import Vector
    grid=np.array(inner[:(p.H+1)*(p.N+1)]).reshape(p.H+1,p.N+1,3)
    # Normals follow the posed torso, including where the shoulder rolls
    # forward. Read the surface in its own material coordinates.
    along,across=np.gradient(grid,axis=(0,1))
    normals=np.cross(across,along)
    normals/=np.maximum(np.linalg.norm(normals,axis=2,keepdims=True),1.e-10)
    cloth=[];faces=[];materials=[]
    anchors=[];directions=[];weights=[]
    axis=grid.mean(axis=1)
    for _ in range(5):
        axis[1:-1]=(axis[:-2]+2*axis[1:-1]+axis[2:])*.25
    lengths=42
    bottom,top=2,p.H-1
    cache={}
    for side in range(4):
        prior=None
        for j in range(bottom,top+1):
            u=j/p.H
            opening=side_opening(u)
            edge=np.array([0,.25-opening,.25+opening,.5,.75-opening,.75+opening,1.])
            start,end=((edge[0],edge[1]),(edge[2],edge[3]),(edge[3],edge[4]),(edge[5],edge[6]))[side]
            row=[]
            for k,t in enumerate(np.linspace(start,end,lengths+1)):
                col=t*p.N
                a=min(p.N-1,int(col));alpha=col-a
                pos=(1-alpha)*grid[j,a]+alpha*grid[j,a+1]
                normal=(1-alpha)*normals[j,a]+alpha*normals[j,a+1]
                normal/=max(1.e-8,np.linalg.norm(normal))
                arm_edge=(lengths-k if side in (0,2) else k)/lengths
                dist=arm_edge*(end-start)*2*np.pi
                radial=pos-axis[j]
                radial[2]*=.25
                radial/=max(1.e-8,np.linalg.norm(radial))
                # At the armpit the instantaneous surface normal can face
                # back into the torso. Bound the outward cloth direction
                # by the overall cross section of the garment.
                compression=np.exp(-((u-.57)/.19)**4)
                blend=compression*np.exp(-(dist/.48)**2)
                normal=(1-.82*blend)*normal+.82*blend*radial
                normal/=max(1.e-8,np.linalg.norm(normal))
                lift=.006+.008*np.sin(np.pi*u)
                # A broad hanging fold with a turned-under lip. It narrows
                # at the pit and collar and runs down the chest, independent
                # of the direction of the humerus.
                window=min(1.,opening/.055)*min(1.,u*8,(1-u)*12)
                lift+=window*(.007*np.exp(-(dist/.075)**2)+.017*np.exp(-((dist-.20)/.105)**2))
                signed=(t+.5)%1.-.5
                ridges=.5+.5*np.cos(15*signed*np.pi+3*u+.5*np.sin(9*u))
                lift+=.005*ridges**3*np.sin(np.pi*u)
                token=(j,round(t,8))
                if token not in cache:
                    cache[token]=len(cloth)
                    cloth.append(pos+normal*lift)
                    anchors.append(pos);directions.append(normal)
                    weights.append(blend)
                row.append(cache[token])
            if prior:
                for k in range(lengths):
                    faces.append((prior[k],prior[k+1],row[k+1],row[k]))
                    materials.append(1 if (k==0 and side==0 or k==lengths-1 and side==3) else 0)
            prior=row
    points=np.asarray(cloth);anchors=np.asarray(anchors);directions=np.asarray(directions)
    # Let the weave span depressions in the underarm instead of following
    # every turn of the inner tunic. Preserve the actual supporting surface
    # and taper the fairing to zero before the shoulder top and waist.
    quads=np.asarray(faces)
    pairs=np.unique(np.sort(np.stack((quads,np.roll(quads,-1,axis=1)),axis=-1).reshape(-1,2),axis=1),axis=0)
    left,right=np.concatenate((pairs,pairs[:,::-1])).T
    degree=np.bincount(left)
    weight=.72*np.asarray(weights)[:,None]
    for _ in range(64):
        average=np.column_stack([np.bincount(left,weights=points[right,i])/degree for i in range(3)])
        points+=weight*(average-points)
        clearance=((points-anchors)*directions).sum(axis=1)
        points+=np.maximum(.004-clearance,0)[:,None]*directions
    return [Vector(v) for v in points],faces,materials


def build(out,root,parent,control,h):
    import importlib.util
    from pathlib import Path
    spec=importlib.util.spec_from_file_location('sewn_shirt_under_wrap',Path(__file__).with_name('sikh_rider_sewn577.py'))
    shirt=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(shirt)
    return shirt.build(out,root,parent,control,h,outer_wrap=outer_wrap)
