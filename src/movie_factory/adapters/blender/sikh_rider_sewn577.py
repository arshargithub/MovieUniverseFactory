"""Tailor a connected open riding coat to the actor and the actual motorcycle poses."""
from pathlib import Path
import importlib.util
import json
import math
import numpy as np

def helper(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod

def build(out, root, parent, control, h, outer_wrap=None):
    jacket=helper('sikh_rider_jacket576')
    patch=root/'results/sikh577-drape/walnut-canvas.png'
    h.checked(patch,'e99b19142126f4f14f89a49429dba5b30f8e82fddeaf4154e6fd5fa438773a3d')
    def dress(bpy,scene,rig,head,textile):
        from mathutils import Matrix,Vector
        from mathutils.bvhtree import BVHTree
        pattern=helper('rider_pattern577');belts=helper('rider_bandolier577');old=helper('sikh_rider_drape577')
        for ob in scene.objects:
            if ob.name.startswith(('Riding jacket |','Rider | skin behind open collar')):ob.hide_render=True
        pose=json.loads(scene['jacket576_poses']);times=(13,37,62,86,111,135,159,184,208)
        to_rig=rig.matrix_world.inverted()@head.matrix_world
        center=to_rig@Vector((0,0,-1.15))
        tree=BVHTree.FromPolygons([tuple(to_rig@v.co) for v in head.data.vertices],[tuple(f.vertices) for f in head.data.polygons])
        group=head.vertex_groups.new(name='Costume neckline overlap')
        for v in head.data.vertices:
            p=to_rig@v.co;front=max(0.,-(p.y-center.y)/max(.001,math.hypot(p.x-center.x,p.y-center.y)))
            level=center.z+.007-.039*front
            w=float(np.clip(.5+(p.z-level)/.15,0,1))
            if w>0:group.add([v.index],w,'REPLACE')
        mod=head.modifiers.new('Enclosed part of neck','MASK');mod.vertex_group=group.name;mod.threshold=.5;mod.use_smooth=True
        def neck(t,skin=False):
            direction=Vector((math.sin(t),-math.cos(t),0));front=max(0,math.cos(t))
            a=center+Vector((0,0,.010-.045*front))
            hit=None
            for dz in (0,.005,.01,.02,.03):
                hit=tree.ray_cast(a+Vector((0,0,dz))+direction*.22,-direction,.44)[0]
                if hit is not None:break
            if hit is None:raise ValueError('SEWN577_MISSING_NECK')
            if skin:return hit+direction*.001
            return hit+direction*(.004+.014*front**3)-Vector((0,0,.047*front**5))
        body_faces=json.loads((root/'results/sikh575-body/body-faces.json').read_text())
        support=helper('rider_deltoid577').ShoulderSupport(bpy,rig,body_faces)
        samples={};widths=[];shoulders={};muscle={}
        for frame in times:
            scene.frame_set(frame)
            for bn,m in pose.get(str(frame),{}).items():rig.pose.bones[bn].matrix_basis=Matrix(m)
            bpy.context.view_layer.update()
            spine=rig.pose.bones['spine01'];basis=spine.matrix@spine.bone.matrix_local.inverted();inv=basis.inverted()
            shoulders[frame]={}
            for side,sign in (('L',1),('R',-1)):
                shoulder=rig.pose.bones['upperarm01.'+side].head
                wrist=rig.pose.bones['wrist.'+side].head
                shoulders[frame][side]=round(sign*(shoulder.x-wrist.x),5)
            garment,faces,shade,body_count=pattern.pattern(basis,rig,neck)
            garment,muscle[frame]=support.fit(bpy,garment)
            # Only cloth on the torso supports a diagonal strap. The arm crossing
            # the chest belongs outside it.
            torso_faces=[f for f in faces if all(i<body_count for i in f)]
            if outer_wrap:
                outer,outer_faces,outer_shades=outer_wrap(pattern,garment)
                start=len(garment)
                garment.extend(outer)
                posed_faces=[tuple(i+start for i in face) for face in outer_faces]
                faces.extend(posed_faces)
                shade.extend(3+i for i in outer_shades)
                torso_faces.extend(posed_faces)
            used=sorted({i for f in torso_faces for i in f})
            cut=belts.cut(np.array([tuple(inv@garment[i]) for i in used]))
            bvh=BVHTree.FromPolygons(garment,torso_faces)
            rows=[[basis@Vector(p) for p in ring] for ring in cut]
            for j,row in enumerate(rows):
                cross=row[4]-row[0];along=rows[min(94,j+1)][2]-rows[max(0,j-1)][2]
                norm=cross.cross(along).normalized()
                if norm.dot(row[2]-basis@Vector((0,0,1.31)))<0:norm=-norm
                hits=[bvh.ray_cast(v+.07*norm,-norm,.19)[0] for v in row]
                valid=[(hit-v).dot(norm) for hit,v in zip(hits,row) if hit is not None]
                if valid:
                    d=np.clip(max(valid)+.003,-.035,.030)
                    for v in row:v+=norm*d
                widths.append((row[-1]-row[0]).length)
            route=[r[2] for r in rows]
            trim,trim_f,trim_idx=old.hardware_mesh(rows,route,rigid_buckle=True)
            # An under-collar follows the face scan and continues underneath
            # both wrap leaves. Gather the front slightly and roll its top
            # toward the skin. This leaves an actual cloth surface behind
            # the opening even when viewed obliquely as the rider reaches.
            neckskin=[]
            for j in range(13):
                u=j/12
                for i in range(pattern.N+1):
                    t=i*math.tau/pattern.N
                    signed=(t+math.pi)%math.tau-math.pi
                    fore=math.exp(-(signed/1.10)**2)
                    t+=.36*fore+(-.12 if i<pattern.N/2 else .12)*fore
                    radial=Vector((math.sin(t),-math.cos(t),0))
                    front=max(0.,math.cos(t));skin=neck(t,True)
                    bottom=neck(t)-radial*.014-Vector((0,0,.035+.015*front))
                    lip=skin+radial*.002+Vector((0,0,.004+.010*front))
                    pos=bottom.lerp(lip,u)
                    pos+=radial*(.0027*math.sin(math.pi*u)+.0017*math.sin(6*t-2*u)*math.sin(math.pi*u))
                    neckskin.append(pos)
            samples[frame]=(garment,[v for r in rows for v in r],old.rounds(rows,route),trim,neckskin)
        def piece(label,which,polys,mats,ids,thickness=.002):
            m=bpy.data.meshes.new(label);m.from_pydata(samples[13][which],[],polys);m.update()
            ob=bpy.data.objects.new(label,m);scene.collection.objects.link(ob);ob.parent=rig
            for material in mats:m.materials.append(material)
            for f,i in zip(m.polygons,ids):f.material_index=i;f.use_smooth=True
            ob.shape_key_add(name='Basis')
            for j,frame in enumerate(times):
                k=ob.shape_key_add(name='Seated fit '+str(frame))
                k.data.foreach_set('co',np.asarray(samples[frame][which],dtype='f').ravel())
                for i in range(max(0,j-1),min(len(times),j+2)):
                    k.value=float(i==j);k.keyframe_insert('value',frame=times[i])
            if thickness:
                solid=ob.modifiers.new('Cloth edge thickness','SOLIDIFY');solid.thickness=thickness;solid.offset=-1
            return ob
        canvas=textile(bpy,'Rider robe | heavy walnut cotton',(.108,.067,.039))
        lapel=textile(bpy,'Rider robe | returned lapel',(.029,.022,.020))
        seam=textile(bpy,'Rider robe | crease of turned edge',(.034,.026,.022))
        tex=bpy.data.images.load(str(patch));tex.pack()
        for mat,amount in ((canvas,.80),(lapel,.64)):
            nodes=mat.node_tree.nodes;links=mat.node_tree.links;bs=nodes['Principled BSDF']
            im=nodes.new('ShaderNodeTexImage');im.image=tex;im.projection='BOX';im.projection_blend=.28
            scale=nodes.new('ShaderNodeVectorMath');scale.operation='SCALE';scale.inputs['Scale'].default_value=1.7
            links.new(nodes.new('ShaderNodeTexCoord').outputs['Generated'],scale.inputs[0]);links.new(scale.outputs[0],im.inputs['Vector'])
            mix=nodes.new('ShaderNodeMixRGB');mix.inputs[0].default_value=amount
            links.new(bs.inputs['Base Color'].links[0].from_socket,mix.inputs[1]);links.new(im.outputs[0],mix.inputs[2]);links.new(mix.outputs[0],bs.inputs['Base Color'])
        materials=[canvas,lapel,seam]
        if outer_wrap:
            outer_canvas=canvas.copy()
            outer_canvas.name='Rider robe | outer wrap, warm walnut'
            mix=next(n for n in outer_canvas.node_tree.nodes if n.type=='MIX_RGB' and n.inputs[0].default_value>.75)
            tint=outer_canvas.node_tree.nodes.new('ShaderNodeMixRGB')
            tint.blend_type='MULTIPLY'
            tint.inputs[0].default_value=.50
            tint.inputs[2].default_value=(.79,.70,.60,1.)
            bs=outer_canvas.node_tree.nodes.get('Principled BSDF')
            outer_canvas.node_tree.links.new(mix.outputs[0],tint.inputs[1])
            outer_canvas.node_tree.links.new(tint.outputs[0],bs.inputs['Base Color'])
            materials.extend([outer_canvas,lapel])
        piece('Rider | continuous tailored riding coat',0,faces,materials,shade)
        leather=textile(bpy,'Rider robe | saddle brown leather',(.158,.068,.028),True)
        welt=textile(bpy,'Rider robe | dark burnished edge',(.102,.039,.016),True)
        brass=textile(bpy,'Rider robe | old brass',(.32,.174,.063),True);brass.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.70
        strip=[(5*j+i,5*(j+1)+i,5*(j+1)+i+1,5*j+i+1) for j in range(94) for i in range(4)]
        piece('Rider | cut leather band',1,strip,[leather,welt],[int(i%4 in (0,3)) for i in range(len(strip))],.003)
        loops=[];matidx=[]
        for k in range(4):
            for ring in range(7):
                for i in range(12):
                    j=(i+1)%12;off=k*96+ring*12;loops.append((off+i,off+j,off+12+j,off+12+i));matidx.append(int(ring in (1,5)))
            loops.extend((tuple(reversed(range(k*96,k*96+12))),tuple(range(k*96+84,k*96+96))));matidx.extend((1,1))
        piece('Rider | band fittings',2,loops,[welt,brass],matidx,0)
        piece('Rider | buckle and stitching',3,trim_f,[welt,brass],trim_idx,0)
        length=pattern.N+1
        skinfaces=[(j*length+i,j*length+i+1,(j+1)*length+i+1,(j+1)*length+i) for j in range(12) for i in range(length-1)]
        piece('Rider | wrapped inner collar',4,skinfaces,[lapel,seam],[int(j//(length-1)==10) for j in range(len(skinfaces))],.001)
        scene['drape577']=True
        return dict(tailoring_samples=list(times),pose_support=muscle,inward_wrist_travel_from_shoulder_m=shoulders,strap_width_range_m=[min(widths),max(widths)],method='Connected torso and set-in sleeves with common armhole vertices. Skin confined to the neck opening.',coat_faces=len(faces),sewn_neck_points=length)
    return jacket.build(out,root,parent,control,h,posed_fitting=dress)
