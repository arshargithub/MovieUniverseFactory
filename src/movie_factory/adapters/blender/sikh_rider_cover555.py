"""Fit the free end of the reviewed turban over the existing facial groom."""
import hashlib
import json

import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

PARENT = 'cd3857ab81af00de03229d263ef9f9b12655e29d10dcd1f4f63c07c97a502289'
PATTERN_FILE = 'clear-cheek-cotton.npz'
PATTERN_HASH = 'da453c0bb8e5b0d591e8349784cb17dc8a9873a8dd7a1efeabedd02cd1a0b099'
COVERED_KEY = 'Cover tucked above left ear'


def groom_geometry(bpy):
    digest = hashlib.sha256()
    count = 0
    for obj in sorted(bpy.context.scene.objects, key=lambda o: o.name):
        if not obj.name.startswith(('Beard |', 'Moustache |')) or obj.hide_render:
            continue
        count += 1
        digest.update(obj.name.encode())
        digest.update(np.asarray(obj.matrix_world, dtype='<f4').tobytes())
        if obj.type == 'MESH':
            points = np.empty(len(obj.data.vertices) * 3, dtype='<f4')
            obj.data.vertices.foreach_get('co', points)
            digest.update(points.tobytes())
        elif obj.type == 'CURVE':
            for spline in obj.data.splines:
                points = spline.bezier_points if spline.type == 'BEZIER' else spline.points
                for point in points:
                    digest.update(np.asarray((*point.co, point.radius), dtype='<f4').tobytes())
        else:
            raise ValueError('UNMEASURED_GROOM_OBJECT: ' + obj.name)
    if not count:
        raise ValueError('MISSING_REVIEWED_GROOM')
    return dict(visible_objects=count, sha256=digest.hexdigest())


def seated_corner(panel, skin, outer):
    seats = []
    direction = Vector((-1, 0, 0))
    for row in range(73, 78):
        for col in (9, 10):
            point = panel[row, col]
            origin = Vector((3, float(point[1]), float(point[2])))
            face = skin.ray_cast(origin, direction, 5)[0]
            wrap = outer.ray_cast(origin, direction, 5)[0]
            if face is None or wrap is None:
                continue
            if face.x + .012 < point[0] < wrap.x - .009:
                seats.append(dict(row=row, col=col, cloth=point.tolist(),
                                  head=list(face), crown=list(wrap)))
    if len(seats) < 4 or not any(s['row'] == 77 and s['col'] == 10 for s in seats):
        raise ValueError('OPPOSITE_TUCK_NOT_SEATED: ' + str(seats))
    return seats


def measure_fold(bpy, panel, skin, outer):
    """Read the actual sewn lining and interposed free end from the wearing file."""
    lining=bpy.data.objects['Crown lining | fitted lower selvage']
    own=lining.data
    sides=('Inner','Outer')
    def read_mesh(mesh):
        verts=[v.co[:] for v in mesh.vertices]
        regions={}
        for side in sides:
            slots={i for i,m in enumerate(mesh.materials) if m and m.name.startswith('Temple fold | '+side)}
            faces=[tuple(p.vertices) for p in mesh.polygons if p.material_index in slots]
            if not faces:raise ValueError('MISSING_TEMPLE_FOLD: '+side)
            regions[side]=BVHTree.FromPolygons(verts,faces)
        return regions
    # The base mesh contains both returns sewn into the inner cap. Use a
    # second BVH with the thickness modifier evaluated as an independent check.
    base=read_mesh(own)
    evaluated=lining.evaluated_get(bpy.context.evaluated_depsgraph_get())
    thick=read_mesh(evaluated.data)
    def trace(ray_surfaces,y,z):
        ray=Vector((1.8,float(y),float(z)))
        answer={}
        for k,s in ray_surfaces.items():
            hit=s.ray_cast(ray,Vector((-1,0,0)),1.25)[0]
            answer[k]=None if hit is None else float(hit.x)
        return answer
    rows=[]
    for i in range(72,78):
        for j in (8,9,10):
            x,y,z=panel[i,j]
            leaf=trace(base,y,z);actual=trace(thick,y,z)
            if None in leaf.values():continue
            rows.append(dict(row=i,col=j,point=[float(x),float(y),float(z)],
                             inner=leaf['Inner'],outer=leaf['Outer'],
                             inner_with_thickness=actual['Inner'],outer_with_thickness=actual['Outer']))
    tip=next((r for r in rows if r['row']==77 and r['col']==10),None)
    if tip is None or not tip['inner']<tip['point'][0]<tip['outer']:
        raise ValueError('TIP_IS_OUTSIDE_RECEIVING_FOLDS: '+str(tip))
    n=sum(r['inner']<r['point'][0]<r['outer'] for r in rows)
    if n<8 or lining.get('retainer_seam_count',0)<14:
        raise ValueError('INSUFFICIENT_TUCK_OVERLAP: '+str(rows))
    # Only the bounded temple patch should receive the garment. Check
    # actual intersections against the fabric triangles, including thickness.
    pids=np.arange(78*11).reshape(78,11)
    faces=np.stack((pids[:-1,:-1],pids[1:,:-1],pids[1:,1:],pids[:-1,1:]),axis=-1)
    cloth=BVHTree.FromPolygons(panel.reshape(-1,3).tolist(),faces.reshape(-1,4).tolist())
    penetration={name: sorted({idx//10 for idx,_ in cloth.overlap(surface)}) for name,surface in thick.items()}
    if any(penetration.values()):
        raise ValueError('TUCK_PENETRATES_RETURN: '+str(penetration))
    outline=[]
    surfaces={'head':skin,'crown':outer,**base}
    for z in np.linspace(.50,.85,147):
        row=trace(surfaces,tip['point'][1],z)
        row['z']=float(z)
        outline.append(row)
    return dict(tip=tip,samples=rows,section=outline,seam_vertices=int(lining['retainer_seam_count']),
                penetration=penetration)


def fit(bpy, head, crown, root, parent, h, sibling):
    h.checked(parent, PARENT)
    old = json.loads((parent.parent / 'patch-evidence.json').read_text())
    cloth = sibling('sikh_rider_tail555')
    cotton = sibling('sikh_rider_cotton554')
    source = root / 'results/sikh555-rider' / PATTERN_FILE
    h.checked(source, PATTERN_HASH)
    with np.load(source, allow_pickle=False) as values:
        rest, panel = values['rest'], values['q']
    released = np.array(old['cloth_controls']['Uncovered'], dtype='f').reshape(78, 11, 3)
    if not np.array_equal(released, rest):
        raise ValueError('RELEASED_COTTON_CHANGED')

    mesh = crown.data
    keys = mesh.shape_keys.key_blocks
    groom_before = groom_geometry(bpy)
    cloth.place(mesh, keys[COVERED_KEY], panel, False, int(crown['seam_start555']))
    # Warp and weft are the first two edge sets. Bias diagonals can change
    # as woven fabric folds or shears. The review records them separately.
    ratio = cotton.edge_lengths(panel)[:1627] / cotton.edge_lengths(rest)[:1627]
    if np.max(abs(ratio - 1)) > .005:
        raise ValueError('COVER_WARP_WEFT_STRAIN')

    guide = root / '.runtime/art-direction/sikh552-head/guides/cloth-smooth.npy'
    original = cloth.coordinates(keys['Uncovered'])[:cloth.COUNT]
    if not np.allclose(original, np.load(guide, allow_pickle=False).reshape(-1, 3),
                       rtol=0, atol=.00001):
        raise ValueError('CROWN_FITTING_GUIDE_CHANGED')
    faces = [tuple(f.vertices) for f in mesh.polygons[:174 * 320]]
    outer = BVHTree.FromPolygons(original.tolist(), faces)
    index = np.arange(panel.shape[0] * panel.shape[1]).reshape(panel.shape[:2])
    quads = np.stack((index[:-1, :-1], index[1:, :-1],
                      index[1:, 1:], index[:-1, 1:]), axis=-1).reshape(-1, 4)
    fabric = BVHTree.FromPolygons(panel.reshape(-1, 3).tolist(), quads.tolist())
    # The first row is sewn into the crown and shares actual boundary edges.
    crossings = sorted({face // 10 for face, _ in fabric.overlap(outer) if face // 10 > 1})
    if crossings:
        raise ValueError('PANEL_PUNCTURES_OUTER_WRAP: ' + str(crossings))

    graph = bpy.context.evaluated_depsgraph_get()
    skin = BVHTree.FromObject(head, graph)
    shoulders = BVHTree.FromObject(bpy.data.objects[cotton.FORM], graph)
    seats = seated_corner(panel, skin, outer)
    retaining=measure_fold(bpy,panel,skin,outer)
    collisions = cotton.collisions(panel, skin, shoulders)
    if any(collisions.values()):
        raise ValueError('COVER_INTERSECTS_FIT: ' + str(collisions))
    crown['fit_face555'] = True
    crown['wearing_states'] = 'Uncovered (0), tucked above left ear (1). Intermediate movement is unqualified.'
    groom_after = groom_geometry(bpy)
    if groom_after != groom_before:
        raise ValueError('CLEARED_GROOM_GEOMETRY_CHANGED')
    section = []
    for z in np.linspace(-.64, .78, 151):
        origin = Vector((3, float(panel[-1,-1,1]), float(z)))
        row = {'z': float(z)}
        for name, surface in (('head', skin), ('crown', outer), ('panel', fabric)):
            hit = surface.ray_cast(origin, Vector((-1, 0, 0)), 2.65)[0]
            row[name] = float(hit.x) if hit is not None else None
        section.append(row)
    keep = ('facial_surface', 'central_length', 'mid_breadth', 'cleared_beard',
            'released_collisions', 'shared_attachment_edges', 'root_positions', 'root_port')
    # Follow the physical edge itself. A single planar slice through its tip
    # can intersect the folded cloth in two disconnected pieces on paper.
    trace=[];distance=0.;last_pt=None
    for t in np.linspace(45,77,129):
        i=min(76,int(t));u=t-i
        v=(1-u)*panel[i,10]+u*panel[i+1,10]
        if last_pt is not None:distance+=float(np.linalg.norm(v-last_pt))
        last_pt=v
        radius=float(np.hypot(v[0],v[1]));d=Vector((v[0]/radius,v[1]/radius,0))
        origin=Vector((0.,0.,float(v[2])))+4*d
        def boundary(tree):
            hit=tree.ray_cast(origin,-d,5)[0]
            return float(hit.dot(d)) if hit is not None else None
        trace.append(dict(row=float(t),distance=distance,radius=radius,skin=boundary(skin),crown=boundary(outer)))
    return dict(**{key: old[key] for key in keep}, covered_collisions=collisions,
                tucked_edge_trace=trace, retaining_fold=retaining,
                groom_readback=dict(parent=groom_before, covered=groom_after),
                material_edge_ratio=[float(ratio.min()), float(ratio.max())],
                outer_wrap_crossing_rows=crossings, terminal=seats,
                tuck_depth_min=min(s['crown'][0] - s['cloth'][0] for s in seats),
                probe=panel[-1, -1].tolist(), plane_y=float(panel[-1, -1, 1]), section=section)


def inspection(bpy,crown,frame):
    """Inspection material touches only the reopened camera scene."""
    mesh=crown.data;start=174*320
    def material(name,rgb):
        m=bpy.data.materials.new(name);m.use_nodes=True
        s=m.node_tree.nodes['Principled BSDF'];s.inputs['Base Color'].default_value=(*rgb,1)
        s.inputs['Roughness'].default_value=.87
        return m
    if frame in (334,335):
        for row,rgb in ((21,(.72,.35,.08)),(40,(.13,.57,.39)),(57,(.72,.38,.35)),(72,(.64,.50,.15))):
            mesh.materials.append(material('Inspection | crosswise thread',rgb))
            for poly in mesh.polygons[start+row*10:start+(row+1)*10]:poly.material_index=len(mesh.materials)-1
        return
    ghost=bpy.data.materials.new('Inspection | left-ear window');ghost.use_nodes=True
    nt=ghost.node_tree;nt.nodes.clear();a=nt.nodes.new('ShaderNodeBsdfTransparent');b=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(a.outputs[0],b.inputs[0])
    lining=bpy.data.objects['Crown lining | fitted lower selvage']
    if frame==369:
        # Leave every face of the actual wrapped panel in place. Removing
        # only the outer crown exposes the traced selvage all the way into
        # its tucked corner, alongside the rider's undisturbed left ear.
        lining.hide_render=True
        for obj in bpy.context.scene.objects:
            if obj.name.startswith('Forehead undercloth'):obj.hide_render=True
        mesh.materials.append(ghost);hide=len(mesh.materials)-1
        mesh.materials.append(material('Inspection | continuous edge',(.17,.69,.50)));tracer=len(mesh.materials)-1
        mesh.materials.append(material('Inspection | same terminal',(.85,.48,.07)));tip=len(mesh.materials)-1
        values=np.empty(len(mesh.polygons),'i');mesh.polygons.foreach_get('material_index',values)
        values[:start]=hide
        for row in range(39,77):
            values[start+row*10+9]=tracer if row<74 else tip
        mesh.polygons.foreach_set('material_index',values);crown.visible_shadow=False;mesh.update()
        return
    if frame == 364:
        # Only the end of the cotton is visible at its actual position. The
        # surface below can be matched directly to the bare left-ear camera.
        for ob in bpy.context.scene.objects:
            if ob.name.startswith(('Crown lining','Forehead undercloth','Beard |','Moustache |')):
                ob.hide_render = True
        mesh.materials.append(ghost)
        mesh.polygons.foreach_set('material_index', np.full(len(mesh.polygons), len(mesh.materials)-1, 'i'))
        mesh.materials.append(material('Inspection | terminal selvage', (.77,.42,.07)))
        for row in range(74,77):
            for col in (8,9):
                mesh.polygons[start+row*10+col].material_index=len(mesh.materials)-1
        crown.visible_shadow=False
        mesh.update()
        return
    for ob,count in ((crown,start),(lining,len(lining.data.polygons))):
        m=ob.data;m.materials.append(ghost);idx=len(m.materials)-1
        pos=np.array([f.center[:] for f in m.polygons]);x,y,z=pos.T
        area=(x>.54)&(((y-.05)/.44)**2+((z-.30)/.47)**2<1)&(np.arange(len(x))<count)
        vals=np.empty(len(x),'i');m.polygons.foreach_get('material_index',vals);fold_slots={i for i,mat in enumerate(m.materials) if mat and mat.name.startswith('Temple fold |')}
        if fold_slots:
            area &= ~np.isin(vals,list(fold_slots))
            # Cut through half of the exterior return only, exposing the
            # free terminal inside the other half of that same sewn fold.
            for slot in sorted(fold_slots):
                outside=m.materials[slot].name.startswith('Temple fold | Outer')
                m.materials[slot]=material('Inspection | cotton fold',(.20,.32,.51) if outside else (.29,.18,.30))
                if outside:area |= (vals==slot)&(y<-.134)
        vals[area]=idx;m.polygons.foreach_set('material_index',vals)
        ob.visible_shadow=False
    mesh.materials.append(material('Inspection | folded cotton corner',(.70,.40,.07)))
    for row in range(72,77):
        for k in (8,9):mesh.polygons[start+row*10+k].material_index=len(mesh.materials)-1
    mesh.update()
