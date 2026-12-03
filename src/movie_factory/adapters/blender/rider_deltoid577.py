"""Continuous deltoid support sampled from this posed donor, independent of cloth topology."""
import math
import numpy as np


class ShoulderSupport:
    def __init__(self, bpy, rig, body_faces):
        self.body=bpy.data.objects['Sikh265 coherent MPFB male']
        self.rig=rig
        groups={g.index:g.name for g in self.body.vertex_groups}
        to_rig=rig.matrix_world.inverted()@self.body.matrix_world
        self.faces={}
        for side,sgn in (('L',1),('R',-1)):
            mask=[]
            for v in self.body.data.vertices:
                p=to_rig@v.co
                if p.x*sgn<.025 or not 1.18<p.z<1.72:
                    mask.append(False);continue
                deform=[groups[g.group].lower() for g in v.groups if g.weight>.035]
                mask.append(any(n.startswith(('upperarm','spine','shoulder','clavicle','neck','breast','chest')) for n in deform))
            self.faces[side]=[f for f in body_faces if all(mask[i] for i in f)]
            if len(self.faces[side])<100:raise ValueError('SHOULDER577_MISSING_SKIN_'+side)
        i=np.arange(192)+.5
        z=1-2*i/len(i);a=i*(math.pi*(3-math.sqrt(5)))
        self.directions=np.column_stack((np.sqrt(1-z*z)*np.cos(a),np.sqrt(1-z*z)*np.sin(a),z))

    def fit(self,bpy,points):
        from mathutils import Vector
        from mathutils.bvhtree import BVHTree
        ob=self.body.evaluated_get(bpy.context.evaluated_depsgraph_get())
        to_rig=self.rig.matrix_world.inverted()@ob.matrix_world
        skin=[to_rig@v.co for v in ob.data.vertices]
        pts=np.asarray(points,dtype=float)
        report={}
        for side,sgn in (('L',1),('R',-1)):
            upper=self.rig.pose.bones['upperarm01.'+side]
            hub=upper.head.lerp(upper.tail,.06)
            tree=BVHTree.FromPolygons(skin,self.faces[side])
            dirs=[];radii=[]
            for direction in self.directions:
                r=Vector(direction);hit,n,_,_=tree.ray_cast(hub+r*.25,-r,.26)
                if hit is None or n.dot(r)<.22:continue
                radius=(hit-hub).dot(r)
                if .024<radius<.178:dirs.append(direction);radii.append(radius)
            if len(dirs)<25:raise ValueError('SHOULDER577_INSUFFICIENT_POSED_SKIN_'+side)
            rel=pts-np.asarray(hub);length=np.linalg.norm(rel,axis=1)
            idx=np.flatnonzero((length<.177)&(length>.027)&(pts[:,0]*sgn>.083))
            unit=rel[idx]/length[idx,None]
            cosine=unit@np.array(dirs).T
            # Six neighboring skin samples make a smooth support surface
            # without projecting neighboring cloth points to different limbs.
            nearest=np.argpartition(cosine,-6,axis=1)[:,-6:]
            weight=np.exp(32*(np.take_along_axis(cosine,nearest,axis=1)-1))
            radius=np.sum(np.array(radii)[nearest]*weight,axis=1)/weight.sum(axis=1)
            top=unit[:,2];lateral=unit[:,0]*sgn
            blend=np.clip((.177-length[idx])/.052,0,1)*np.clip((top+.55)/.62,0,1)*np.clip((lateral+.50)/.65,0,1)
            blend*=np.clip((cosine.max(axis=1)-.87)/.09,0,1)
            ease=.013+.005*(1-np.maximum(0,top))
            change=np.clip(radius+ease-length[idx],-.047,.024)*(.84*blend)
            pts[idx]+=unit*change[:,None]
            report[side]=dict(usable_rays=len(dirs),affected_vertices=int(np.sum(abs(change)>.001)),max_shift_m=float(np.abs(change).max(initial=0)))
        return [Vector(p) for p in pts],report
