"""Fit the credited MPFB shirt to the native body and drape the two chest layers on it."""
from pathlib import Path
import math
import numpy as np


def fit(bpy,root,rig,body,xyz,skinmesh,textile,check,posed=False):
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
        pts[region]+=v[region]/rr[region,None]*vol[region,None]*(.85 if posed else 1.)
    import importlib.util
    spec=importlib.util.spec_from_file_location('bound576',Path(__file__).with_name('sikh_rider_bound576.py'))
    bound=importlib.util.module_from_spec(spec);spec.loader.exec_module(bound)
    return bound.finish(bpy,rig,body,xyz,pts,fac,refs,skinmesh,textile,root,posed)
