"""Pose-space fitting of a sewn neckline and independently cut leather bandolier."""
from pathlib import Path
import importlib.util
import math
import json
import numpy as np


def build(out, root, parent, control, h):
    path=Path(__file__).with_name('sikh_rider_jacket576.py')
    spec=importlib.util.spec_from_file_location('rider_jacket',path)
    jacket=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(jacket)
    patch=root/'results/sikh576-jacket/canvas.png'
    h.checked(patch,'7161d37bf4f45c5638c69a08f8ac8e04333c163480a728e615f8a42009b9b65e')
    def fit_and_finish(bpy,scene,rig,head,textile):
        result=fit(bpy,scene,rig,head,textile)
        cloth=bpy.data.images.load(str(patch),check_existing=False)
        cloth.pack()
        for name in ('washed tobacco canvas','deep umber folded canvas','lapel welt'):
            mat=bpy.data.materials['Rider | '+name]
            nodes=mat.node_tree.nodes;links=mat.node_tree.links
            tex=nodes.new('ShaderNodeTexImage');tex.image=cloth;tex.projection='BOX';tex.projection_blend=.3
            scale=nodes.new('ShaderNodeVectorMath');scale.operation='SCALE';scale.inputs['Scale'].default_value=8.5
            links.new(nodes.new('ShaderNodeTexCoord').outputs['Generated'],scale.inputs[0]);links.new(scale.outputs[0],tex.inputs[0])
            mix=nodes.new('ShaderNodeMixRGB');mix.inputs[0].default_value=.46 if name.startswith('washed') else .24
            color=nodes['Principled BSDF'].inputs['Base Color']
            links.new(color.links[0].from_socket,mix.inputs[1]);links.new(tex.outputs['Color'],mix.inputs[2]);links.new(mix.outputs[0],color)
        return result
    return jacket.build(out,root,parent,control,h,posed_fitting=fit_and_finish)


def fit(bpy,scene,rig,head,textile):
    from mathutils import Vector,Matrix,geometry
    from mathutils.bvhtree import BVHTree
    coat=bpy.data.objects['Riding jacket | Elvaerwyn riding coat']
    neutral=[v.co.copy() for v in coat.data.vertices]
    # Use torso triangles only. Otherwise the arm passing across the chest
    # can capture the leather, which belongs under the forearm.
    faces=[tuple(f.vertices) for f in coat.data.polygons
           if all(abs(neutral[i].x)<.255 and neutral[i].z>.875 for i in f.vertices)]
    path=Path(__file__).with_name('rider_bandolier577.py')
    spec=importlib.util.spec_from_file_location('rider_leather',path)
    leather=importlib.util.module_from_spec(spec);spec.loader.exec_module(leather)
    torso_indices=sorted({i for face in faces for i in face})
    neck_ids=list(coat['neck_indices'])
    angles=np.unwrap([math.atan2(neutral[i].x,-neutral[i].y-.006) for i in neck_ids])
    turns=angles[0]+np.sign(angles[-1]-angles[0])*np.arange(len(neck_ids))*math.tau/len(neck_ids)
    face_to_rig=rig.matrix_world.inverted()@head.matrix_world
    ntree=BVHTree.FromPolygons([tuple(face_to_rig@v.co) for v in head.data.vertices],[tuple(f.vertices) for f in head.data.polygons])
    center=face_to_rig@Vector((0,0,-1.15))
    # Keep a short neck overlap inside the sewn facing. The actor's original
    # detached neck ends in long triangles; its excess below this seam belongs
    # inside the separate body. A live mask preserves the editable head and keys.
    group=head.vertex_groups.new(name='Wardrobe | visible above collar')
    for vertex in head.data.vertices:
        point=face_to_rig@vertex.co
        below_hem=center.z-.011+.21*(point.y-center.y)
        weight=float(np.clip(.5+(point.z-below_hem)/.15,0,1))
        if weight>0:group.add([vertex.index],weight,'REPLACE')
    trim=head.modifiers.new('Wardrobe only | enclosed neck overlap','MASK')
    trim.vertex_group=group.name;trim.threshold=.5;trim.use_smooth=True
    witnesses={}
    samples={};widths=[];saved=json.loads(scene['jacket576_poses'])
    times=(13,37,62,86,111,135,159,184,208)
    spec=importlib.util.spec_from_file_location('rider_sleeve',Path(__file__).with_name('rider_sleeve577.py'))
    sleeve=importlib.util.module_from_spec(spec);spec.loader.exec_module(sleeve)
    strain=sleeve.build_shoulders(bpy,rig,coat,scene,times,saved)
    for frame in times:
        scene.frame_set(frame)
        for label,matrix in saved.get(str(frame),{}).items():
            rig.pose.bones[label].matrix_basis=Matrix(matrix)
        bpy.context.view_layer.update()
        e=coat.evaluated_get(bpy.context.evaluated_depsgraph_get())
        pos=[v.co.copy() for v in e.data.vertices][:len(neutral)]
        spine=rig.pose.bones['spine01']
        basis=spine.matrix@spine.bone.matrix_local.inverted();inverse=basis.inverted()
        torso=np.array([tuple(inverse@pos[i]) for i in torso_indices])
        cut=leather.cut(torso)
        rows=[[basis@Vector(v) for v in ring] for ring in cut]
        # Seat the strip on the actual cloth. A convex sleeve envelope can
        # leave a deep air pocket across the hollow between neck and shoulder.
        surface=BVHTree.FromPolygons(pos,faces,all_triangles=True)
        offsets=[]
        for j,row in enumerate(rows):
            across=row[-1]-row[0]
            along=rows[min(j+1,len(rows)-1)][2]-rows[max(j-1,0)][2]
            normal=across.cross(along).normalized()
            outward=row[2]-(basis@Vector((0,0,1.30)))
            if normal.dot(outward)<0:normal=-normal
            lift=[]
            for pt in row:
                hit=surface.ray_cast(pt+normal*.060,-normal,.125)[0]
                if hit is not None:lift.append((hit-pt).dot(normal))
            offsets.append(normal*max(-.030,min(.025,max(lift)+.003)) if lift else Vector((0,0,0)))
        for j,row in enumerate(rows):
            move=(offsets[max(0,j-1)]+2*offsets[j]+offsets[min(len(rows)-1,j+1)])/4
            for pt in row:pt+=move
        strap=[v for row in rows for v in row]
        route=[row[2] for row in rows]
        widths.extend((row[0]-row[-1]).length for row in rows)
        turns=angles_for_pose([pos[i] for i in neck_ids],center)
        hem=[]
        for turn in turns:
            d=Vector((math.sin(turn),-math.cos(turn),0))
            axis=center+Vector((0,0,.010-.058*max(0,math.cos(turn))))
            # The fitted scan ends obliquely under the jaw. Raise only points
            # whose requested collar height falls beyond the captured neck.
            hit=None
            for dz in (0,.004,.008,.012,.016,.020,.024,.028,.032,.036,.040,.044):
                hit=ntree.ray_cast(axis+Vector((0,0,dz))+d*.22,-d,.44)[0]
                if hit is not None:break
            if hit is None: raise ValueError('DRAPE577_NECK_NOT_OBSERVED')
            low=pos[neck_ids[len(hem)]]
            tip=hit+d*.005
            # Preserve full nape overlap. A real chest inset fills the lower
            # opening behind the wrap instead of a collar reaching up to the chin.
            openness=max(0.,math.cos(turn))**4
            hem.append(tip.lerp(low,.23*openness))
        collar=[]
        for j in range(9):
            t=j/8
            for i,idx in enumerate(neck_ids):
                low=pos[idx];end=hem[i]
                out=Vector((math.sin(turns[i]),-math.cos(turns[i]),0))
                point=low.lerp(end,t)+out*(.005*math.sin(math.pi*t))
                # The donor neck flares below its upper edge. Enclose its
                # surface throughout the raised collar, not only at the hem.
                axis=Vector((center.x,center.y,point.z))
                ray=Vector((point.x-axis.x,point.y-axis.y,0)).normalized()
                if ray.length and math.cos(turns[i])<.76:
                    skin=ntree.ray_cast(axis+ray*.23,-ray,.45)[0]
                    if skin and (skin-axis).dot(ray)>0:
                        radius=max((point-axis).length,(skin-axis).dot(ray)+.004)
                        point=axis+ray*radius
                collar.append(point)
        hardware=[]
        for idx in (7,11,15,19):
            for row in (idx-1,idx+1):
                l=rows[row];normal=(l[-1]-l[0]).cross(route[row+1]-route[row-1]).normalized()
                if normal.y>0:normal=-normal
                hardware.extend((l[1]+normal*.003,l[3]+normal*.003))
        trim_verts,trim_faces,trim_mats=hardware_mesh(rows,route)
        samples[frame]=[collar,strap,hardware,rounds(rows,route),trim_verts]
        if frame in (13,111,208):
            witnesses[str(frame)]={'hem':[[round(v,5) for v in point] for point in hem[::8]],'neckline':[[round(v,5) for v in pos[i]] for i in neck_ids[::8]]}
    def panel(name,index,polys,materials,indices):
        verts=samples[times[0]][index]
        mesh=bpy.data.meshes.new(name);mesh.from_pydata(verts,[],polys);mesh.update()
        ob=bpy.data.objects.new(name,mesh);scene.collection.objects.link(ob);ob.parent=rig
        for mat in materials:mesh.materials.append(mat)
        for f,material in zip(mesh.polygons,indices):f.material_index=material;f.use_smooth=True
        ob.shape_key_add(name='Basis')
        for count,frame in enumerate(times):
            key=ob.shape_key_add(name='Fit at '+str(frame))
            for dst,v in zip(key.data,samples[frame][index]):dst.co=v
            for k in range(max(0,count-1),min(len(times),count+2)):
                key.value=float(k==count);key.keyframe_insert(data_path='value',frame=times[k])
        mod=ob.modifiers.new('Cut edge thickness','SOLIDIFY');mod.thickness=.002;mod.offset=-1
    length=len(neck_ids);collar_faces=[]
    for j in range(8):
        for i in range(length):
            k=(i+1)%length
            collar_faces.append((j*length+i,j*length+k,(j+1)*length+k,(j+1)*length+i))
    cloth=coat.data.materials[0]
    lining=textile(bpy,'Rider | inner wrap',(.036,.030,.027))
    collar_ids=[int(math.cos(turns[i])>.40 and j<6) for j in range(8) for i in range(length)]
    panel('Rider | sewn neckline',0,collar_faces,[cloth,lining],collar_ids)
    strip=[(5*j+i,5*(j+1)+i,5*(j+1)+i+1,5*j+i+1) for j in range(94) for i in range(4)]
    mats=[textile(bpy,'Separate leather',(.132,.057,.028),True),textile(bpy,'Turned leather selvage',(.103,.041,.018),True)]
    panel('Rider | separately cut bandolier',1,strip,mats,[int(i%4 in (0,3)) for i in range(len(strip))])
    panel('Rider | leather keepers',2,[(i,i+1,i+3,i+2) for i in range(0,16,4)],[mats[1]],[0]*4)
    # The production owns the painted reference. Reuse its canvas grain on
    # the cloth, in garment-local coordinates so it follows the actor.
    loops=[];material_ids=[]
    for k in range(4):
        for ring in range(7):
            for i in range(12):
                j=(i+1)%12;offset=k*96+ring*12
                loops.append((offset+i,offset+j,offset+12+j,offset+12+i))
                material_ids.append(int(ring in (1,5)))
        loops.append(tuple(reversed(range(k*96,k*96+12))));material_ids.append(1)
        loops.append(tuple(range(k*96+84,k*96+96)));material_ids.append(1)
    brass=textile(bpy,'Rider | worn brass on keepers',(.285,.135,.044),True)
    brass.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.72
    panel('Rider | fitted bandolier details',3,loops,[mats[1],brass],material_ids)
    panel('Rider | bandolier adjustment and welts',4,trim_faces,[mats[1],brass],trim_mats)
    scene['drape577']=True
    torso_probe=dict(vertices=[dict(index=i,rest=list(neutral[i]),posed=list(pos[i])) for i in range(1770)],matrix=[list(v) for v in rig.matrix_world],
        joints={name:dict(rest=list(rig.data.bones[name].head_local),pose=list(rig.pose.bones[name].head)) for name in ('shoulder01.R','upperarm01.R','lowerarm01.R','spine01')})
    return dict(strain=strain,shoulder_probe_208=torso_probe,tailoring_samples=list(times),strap_width_range_m=[min(widths),max(widths)],sewn_neck_points=length,queried_seams=witnesses)


def identify_contact(scene, camera, view=315):
    """Identify the visible nape and shoulder surfaces in the frozen reverse camera."""
    import bpy
    from mathutils import Vector
    dg=bpy.context.evaluated_depsgraph_get()
    eye=camera.matrix_world.translation
    locations=[(346,360),(350,367),(358,365),(331,361),(345,348),(345,379),(368,408),(389,419),(405,422),(435,424)]
    rows=[]
    if view==324:
        locations=[(359,385),(362,395),(375,382),(399,390),(408,408),(347,400),(390,375)]
    for x,y in locations:
        direction=camera.matrix_world.to_quaternion()@Vector(((x+.5-384)/768*36/58,(384-y-.5)/768*36/58,-1))
        ray=direction.normalized()
        hits=[]
        for ob in scene.objects:
            if ob.type!='MESH' or ob.hide_render or not ob.visible_get():continue
            if not all(any(not coll.hide_render for coll in ob.users_collection) for _ in (0,)):continue
            e=ob.evaluated_get(dg);inv=e.matrix_world.inverted_safe()
            ok,point,_,_=e.ray_cast(inv@eye,(inv.to_3x3()@ray).normalized())
            if ok:
                loc=e.matrix_world@point
                hits.append(((loc-eye).length,ob.name,tuple(loc)))
        rows.append(dict(pixel=[x,y],nearest=sorted(hits)[:3]))
    return rows


def angles_for_pose(points,center):
    from mathutils import Vector
    import numpy as np,math
    # A deep front V uses many more vertices than the nape. Giving every
    # vertex an equal share of the circle twists the rear seam toward the ear.
    coords=np.array(points)
    cy=center.y-.42*(coords[:,2]-center.z)
    raw=np.arctan2(coords[:,0]-center.x,-(coords[:,1]-cy))
    front=int(np.argmin(coords[:,2]))
    seq=np.unwrap(np.roll(raw,-front))
    sense=1 if seq[-1]>seq[0] else -1
    polar=np.maximum.accumulate(np.clip((seq-seq[0])*sense,0,2*math.pi))
    linear=np.arange(len(seq))*2*math.pi/len(seq)
    angles=sense*(.94*polar+.06*linear)+seq[0]
    return np.roll(angles,front)

def rounds(rows,route):
    from mathutils import Vector
    import math
    out=[]
    for at in (20,24,28,32):
        c=rows[at][2]
        x=(rows[at][-1]-rows[at][0]).normalized()
        t=(route[at+1]-route[at-1]).normalized()
        normal=x.cross(t).normalized()
        if normal.y>0:normal=-normal
        c=c+normal*.011
        for distance,r in ((-.027,.009),(-.026,.012),(-.019,.012),(-.018,.010),(.017,.010),(.018,.012),(.025,.012),(.026,.008)):
            for j in range(12):
                angle=j*math.tau/12
                out.append(c+x*distance+r*(normal*math.cos(angle)+t*math.sin(angle)))
    return out

def hardware_mesh(rows,route,rigid_buckle=False):
    """A rectangular brass adjustment slide and the two pressed seam lines."""
    from mathutils import Vector
    vertices=[];faces=[];materials=[]
    def line(path,material,radius):
        start=len(vertices)
        for i,p in enumerate(path):
            tangent=(path[min(i+1,len(path)-1)]-path[max(0,i-1)]).normalized()
            if tangent.length==0:raise ValueError('FLAT_TRIM_EDGE')
            u=tangent.orthogonal().normalized();v=tangent.cross(u)
            from math import tau,cos,sin
            for j in range(8):
                a=j*tau/8
                vertices.append(p+radius*(u*cos(a)+v*sin(a)))
        for i in range(len(path)-1):
            for j in range(8):
                a=start+8*i+j;b=start+8*i+(j+1)%8
                faces.append((a,b,b+8,a+8));materials.append(material)
    for frac in (.09,.91):
        path=[]
        for i,row in enumerate(rows):
            x=(row[-1]-row[0]).normalized()
            t=(route[min(i+1,len(rows)-1)]-route[max(0,i-1)]).normalized()
            normal=x.cross(t).normalized()
            if normal.dot(row[2]-Vector((0,0,1.30)))<0:normal=-normal
            path.append(row[0].lerp(row[-1],frac)+normal*.0012)
        line(path,0,.0009)
    a,b=37,40
    points=[]
    for i,frac in ((a,-.025),(a,1.025),(b,1.025),(b,-.025),(a,-.025)):
        row=rows[i];x=(row[-1]-row[0]).normalized()
        n=x.cross(route[i+1]-route[i-1]).normalized()
        if n.y>0:n=-n
        points.append(row[0].lerp(row[-1],frac)+n*.003)
    if rigid_buckle:
        # A buckle is rigid. Its two long bars must clear the intervening
        # rows of leather even where the underlying chest curves forward.
        start,end=rows[a],rows[b]
        x=((start[-1]-start[0])+(end[-1]-end[0])).normalized()
        stride=route[b]-route[a]
        y=(stride-x*stride.dot(x)).normalized()
        normal=x.cross(y).normalized()
        if normal.y>0:normal=-normal
        center=(route[a]+route[b])/2
        rise=max((v-center).dot(normal) for row in rows[a:b+1] for v in row)
        center+=normal*(rise+.003)
        hx=((start[-1]-start[0]).length+(end[-1]-end[0]).length)*.2625
        hy=abs(stride.dot(y))/2
        points=[center+ix*hx*x+iy*hy*y for ix,iy in ((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))]
    line(points,1,.0027)
    line([points[0].lerp(points[3],.48),points[1].lerp(points[2],.48)],1,.002)
    return vertices,faces,materials
