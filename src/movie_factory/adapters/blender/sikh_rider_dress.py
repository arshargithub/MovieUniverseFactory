"""Shot-scale turban and rooted growth on the exact two-view FaceBuilder source."""
from math import sin,cos,pi,exp,sqrt
from pathlib import Path
from random import Random

EDIT=dict(kind="sikh_rider_dressed_head",target="Sikh rider head",phase="dressed_uncover")
BASE=".runtime/factory-native/sikh552-rider-face-turban-c4-r1-fit/scene.blend"
SHA="481c0fe2abc4364fe26b335f046903038a798e21c85ea58fb148e03b69d40f6f"
def validate(recipe):
    if recipe!=dict(operation="nihang_patch",frame=310,width=768,height=768,samples=16,edits=[EDIT]):
        raise ValueError("SIKH_DRESS_RECIPE")

def pigment(bpy,name,color,rough,grain,bump_strength):
    mat=bpy.data.materials.new(name)
    mat.diffuse_color=(*color,1)
    mat.use_nodes=True
    tree=mat.node_tree
    shader=tree.nodes.get("Principled BSDF")
    shader.inputs["Roughness"].default_value=rough
    shader.inputs["Specular IOR Level"].default_value=.23
    n=tree.nodes.new("ShaderNodeTexNoise");n.inputs["Scale"].default_value=grain
    n.inputs["Detail"].default_value=3
    tex=tree.nodes.new("ShaderNodeTexCoord")
    tree.links.new(tex.outputs["Object"],n.inputs["Vector"])
    ramp=tree.nodes.new("ShaderNodeValToRGB")
    for item,k in zip(ramp.color_ramp.elements,[.68,1.34]):
        item.color=tuple(c*k for c in color)+(1,)
    tree.links.new(n.outputs["Fac"],ramp.inputs[0]);tree.links.new(ramp.outputs[0],shader.inputs["Base Color"])
    bump=tree.nodes.new("ShaderNodeBump");bump.inputs["Strength"].default_value=bump_strength;bump.inputs["Distance"].default_value=.002
    tree.links.new(n.outputs["Fac"],bump.inputs["Height"]);tree.links.new(bump.outputs[0],shader.inputs["Normal"])
    return mat

def surface(bpy,name,rows,material):
    verts=[p for row in rows for p in row];n=len(rows[0])
    faces=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(len(rows)-1) for j in range(n-1)]
    mesh=bpy.data.meshes.new(name);mesh.from_pydata(verts,[],faces);mesh.update()
    obj=bpy.data.objects.new(name,mesh);bpy.context.scene.collection.objects.link(obj)
    obj.data.materials.append(material)
    for f in mesh.polygons:f.use_smooth=True
    return obj

def crown(bpy):
    from mathutils import Vector
    cloth=pigment(bpy,"Washed indigo cotton",(.031,.043,.097),.84,175,.18)
    under=pigment(bpy,"Ochre undercloth",(.37,.186,.040),.83,150,.12)
    def form(a,h,lift=0):
        # Fabric follows a low oval with additional posterior volume. h measures
        # height inside the wrap, independently of the slant of its courses.
        radii=[(-.45,.76),(.05,.88),(.42,.965),(.76,.995),(1.02,.94),(1.27,.78),(1.47,.52),(1.61,.2),(1.66,.01)]
        ring=next(((x0,r0,x1,r1) for (x0,r0),(x1,r1) in zip(radii,radii[1:]) if h<=x1),None)
        if ring:
            x0,r0,x1,r1=ring;rad=r0+(r1-r0)*max(0,min(1,(h-x0)/(x1-x0)))
        else:rad=.01
        return Vector(((rad+lift)*sin(a)-.04*max(h,0)/1.7,
                      .015-(rad*1.12+lift)*cos(a),h+.21))
    # An underwrap closes the top and keeps the forehead V covered between laps.
    liner=[]
    for i in range(121):
        a=2*pi*i/120
        bottom=.05+.42*max(cos(a),0)**2
        liner.append([form(a,bottom+(1.66-bottom)*j/55,-.012) for j in range(56)])
    backing=surface(bpy,"Crown lining",liner,cloth)
    saffron=[]
    for i in range(49):
        a=-.75+1.5*i/48
        z=.38+.13*cos(a*1.6)
        saffron.append([form(a,z+.32*j/16,.003) for j in range(17)])
    band=surface(bpy,"Forehead undercloth",saffron,under)
    turns=6.35
    start=1.55
    rows=[]
    res=1100;across=18
    for i in range(res+1):
        t=turns*i/res
        a=start+t*2*pi
        level=t/turns
        # As it passes over the scalp the ribbon changes obliquity, with a
        # crossed front near the base and a compact fan at the nape.
        # Slope changes on successive courses on the far side, leaving long
        # legible diagonals through each side of the front.
        from math import floor
        turn=floor(t);phase=t-turn
        smooth=min(1,phase/.20);smooth=smooth*smooth*(3-2*smooth)
        slope=(1-smooth)*cos(pi*(turn-1)*.82)+smooth*cos(pi*turn*.82)
        lower=.09+1.45*level+.17*cos(a)-(.16+.38*(1-level))*slope*sin(a)
        width=.48-.20*level
        row=[]
        for j in range(across+1):
            v=j/across
            h=lower+width*v
            h=min(h,1.652)-.028*sin(3*a+2.7*t)*sin(pi*v)
            corr=.022*sin(2*pi*(v*2.35+.17*sin(2*a+t)))+.007*sin(2*pi*(v*5+.21*cos(a)))
            lift=.05+.021*level+corr+.024*sin(pi*v)**.55+.009*cos(3*a+.8*t)
            row.append(form(a,h,lift))
        rows.append(row)
    # Continue the end from the same selvages above the wearer's left ear.
    edge=rows[0];mid=(edge[0]+edge[-1])*.5
    trail=[]
    for i in range(81):
        t=1-i/80;row=[]
        for j,p in enumerate(edge):
            v=j/across
            target=Vector((.77+.075*sin(5*t)+.07*(v-.5),
                           .32+.42*t+(v-.5)*(.15+.05*t),
                           mid.z-1.48*t+.095*sin(v*4+2*t)*t))
            mix=min(1,t*4);mix=mix*mix*(3-2*mix)
            base=p.lerp(target,mix);base.z=(1-t)*p.z+t*(mid.z-1.48)+.035*t*sin(5*v+4*t)
            row.append(base)
        trail.append(row)
    wrap=surface(bpy,"Pagg | continuous wrapped cloth and tucked end",trail[:-1]+rows,cloth)
    solid=wrap.modifiers.new("Folded selvage thickness","SOLIDIFY");solid.thickness=.013
    wrap["construction"]="Continuous pleated cloth; loose end emerges at the wearer's left ear."
    wrap["ear_tuck_row"]=80
    backing.parent=wrap;band.parent=wrap
    return wrap

def groom(bpy,head):
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    tree=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    rng=Random(552)
    shades=[pigment(bpy,n,c,.85,65,.05) for n,c in [
        ("Beard | dark umber",(.018,.013,.011)),("Beard | warm dark",(.038,.025,.019)),("Beard | sun-touched",(.069,.047,.033))]]
    data=bpy.data.curves.new("Rooted beard and moustache","CURVE");data.dimensions="3D";data.resolution_u=1;data.bevel_depth=.0055;data.bevel_resolution=1
    for m in shades:data.materials.append(m)
    obj=bpy.data.objects.new("Beard | cheek, jaw and moustache growth",data);bpy.context.scene.collection.objects.link(obj)
    def strand(points,thick,shade):
        sp=data.splines.new("POLY");sp.points.add(len(points)-1);sp.material_index=shade
        for j,(p,x) in enumerate(zip(sp.points,points)):
            t=j/(len(points)-1)
            p.co=(*x,1);p.radius=thick*(.15+.85*(1-t**2))*(.72+.28*min(1,t*9))
    def root_at(a,z):
        d=Vector((sin(a),-cos(a),0))
        p,_,_,_=tree.ray_cast(d*3+Vector((0,0,z)),-d,5)
        return p,d
    for _ in range(11500):
        a=rng.uniform(-1.55,1.55);side=abs(a)/1.55
        upper=-.49+.75*side**1.15+ rng.uniform(-.035,.035)
        bottom=-.82+.24*side
        z=rng.uniform(bottom,upper)
        p,d=root_at(a,z)
        if p is None:continue
        span=(z+1.56-.32*side**2)*rng.uniform(.48,1.04)
        if rng.random()<.18:span*=.53
        amp=rng.uniform(.018,.065);phase=rng.random()*2*pi
        points=[]
        for j in range(19):
            t=j/18
            endx=.88*p.x+.12*sin(2*a)
            x=p.x*(1-t)+endx*t+amp*sin(8*t+phase)*t+.08*sin(a)*sin(pi*t)
            y=p.y+(-.15-.28*side)*t-.13*sin(pi*t)+.8*amp*(cos(10*t+phase)-cos(phase))*t
            points.append((x,y,z-span*t))
        strand(points,rng.uniform(.56,1.65),rng.choices([0,1,2],[.73,.24,.03])[0])
    for side in (-1,1):
        for _ in range(750):
            x=side*rng.uniform(.018,.32);z=-.315+.044*cos(x*7)+rng.uniform(-.034,.035)
            p,_,_,_=tree.ray_cast(Vector((x,-3,z)),Vector((0,1,0)),5)
            if p is None:continue
            pts=[];length=rng.uniform(.19,.42)
            for j in range(16):
                t=j/15
                xx=x+side*length*t;zz=z-.12*sin(pi*t*.78)-.045*t
                tip,_,_,_=tree.ray_cast(Vector((xx,-3,zz)),Vector((0,1,0)),5)
                yy=(tip.y if tip else p.y)-.025-.065*sin(pi*t)
                pts.append((xx,yy,zz))
            strand(pts,rng.uniform(.48,1.25),int(rng.random()>.83))
    return obj

def build(out,job,control,head_module):
    import bpy, addon_utils, importlib, pwd, os, sys
    validate(job["recipe"])
    root=Path(job["repository_root"]).resolve(strict=True);parent=Path(job["parent_native"]).resolve(strict=True)
    if parent!=(root/BASE).resolve(strict=True):raise ValueError("SIKH_DRESS_SOURCE")
    head_module.checked(parent,SHA)
    path=Path(pwd.getpwuid(os.getuid()).pw_dir)/"Library/Application Support/Blender"/(".".join(map(str,bpy.app.version[:2])))/"extensions/user_default"
    sys.path.insert(0,str(path))
    if addon_utils.enable("keentools",default_set=True) is None: raise RuntimeError("FACEBUILDER_EXTENSION_ENABLE")
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)["blocked_drivers"]: raise ValueError("SIKH_DRESS_DRIVER")
    cfg=importlib.import_module("keentools.addon_config").fb_settings()
    head=cfg.get_head(0)
    if head is None or len(head.cameras)!=2:raise ValueError("SIKH_DRESS_FITTED_CAMERAS")
    mats=importlib.import_module("keentools.utils.materials")
    cfg.tex_width=1024;cfg.tex_height=1024
    bake=mats.bake_tex(0,head.preview_texture_name())
    if not bake.success:raise RuntimeError("FACEBUILDER_TEX:"+str(bake.error_message))
    mat=mats.show_texture_in_mat(head.preview_texture_name(),"Sikh rider skin")
    obj=head.headobj
    obj.data.materials.clear();obj.data.materials.append(mat)
    crown_obj=crown(bpy);beard=groom(bpy,obj)
    crown_obj.parent=obj;beard.parent=obj
    obj["mf_dressed"]=True
    bpy.context.view_layer.update()
    snap=head_module.snapshot(bpy)
    head_module.report(out,"snapshot.json",snap)
    head_module.report(out,"dependencies.json",control.dependencies(bpy,root))
    head_module.report(out,"script-diagnostics.json",control.script_diagnostics(bpy))
    head_module.report(out,"patch-evidence.json",dict(snap=snap,fit_source=BASE,texture=head.preview_texture_name(),separate_parts=[obj.name,crown_obj.name,beard.name]))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/"scene.blend"),compress=True,check_existing=False)
    return ["scene.blend","snapshot.json","dependencies.json","script-diagnostics.json","patch-evidence.json"]
