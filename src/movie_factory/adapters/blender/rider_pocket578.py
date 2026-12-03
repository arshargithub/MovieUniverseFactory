"""Inspect the actual fitted turban hem and head, and lay the free end into their gap."""
from pathlib import Path
import numpy as np

def pocket(bpy,crown,first,out,*,negative=False):
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    from mathutils import Matrix
    frame=crown.matrix_world.inverted()
    dg=bpy.context.evaluated_depsgraph_get()
    head=bpy.data.objects['Sikh rider head'].evaluated_get(dg)
    mv=frame@head.matrix_world
    headverts=[mv@v.co for v in head.data.vertices]
    skin=BVHTree.FromPolygons(headverts,[tuple(p.vertices) for p in head.data.polygons])
    # Only the original wrap is an obstacle. The old loose end is replaced
    # in this derivative and cannot be allowed to define its own pocket.
    verts=[v.co.copy() for v in crown.data.vertices[:first]]
    polys=[tuple(f.vertices) for f in crown.data.polygons if max(f.vertices)<first]
    shell=BVHTree.FromPolygons(verts,polys)
    if negative:
        fitting={}
        for tag,points,faces in [('crown',verts,polys),('skin',headverts,[tuple(f.vertices) for f in head.data.polygons])]:
            xyz=np.asarray(points,dtype='f')
            reach=(xyz[:,0]<-.12)&(xyz[:,1]>-1.12)&(xyz[:,1]<.60)&(xyz[:,2]>-1.60)&(xyz[:,2]<.26)
            tri=np.array([(f[0],f[k],f[k+1]) for f in faces for k in range(1,len(f)-1)],dtype='i')
            tri=tri[reach[tri].any(1)]
            ix,ff=np.unique(tri.ravel(),return_inverse=True)
            fitting[tag+'_vertices']=xyz[ix];fitting[tag+'_triangles']=ff.reshape(-1,3)
        np.savez_compressed(out/'source-side-input-surfaces.npz',**fitting)
    ys=np.linspace(-1.15,.62,143);zs=np.linspace(-1.1,.60,138) if negative else np.linspace(-.55,.95,122)
    head_x=np.full((len(zs),len(ys)),np.nan);crown_x=head_x.copy()
    for j,z in enumerate(zs):
        for i,y in enumerate(ys):
            side=-1 if negative else 1
            origin=Vector((2.*side,y,z));direction=Vector((-side,0,0))
            for b,array in [(shell,crown_x),(skin,head_x)]:
                hit=b.ray_cast(origin,direction,2.)[0]
                if hit:array[j,i]=hit.x
    hem_curve=[]
    for i,y in enumerate(ys):
        levels=np.flatnonzero(np.isfinite(crown_x[:,i]))
        hem_curve.append(zs[levels[0]] if len(levels) else np.nan)
    np.savez_compressed(out/('sewn-ear-pocket.npz' if negative else 'measured-ear-pocket.npz'),y=ys,z=zs,skin=head_x,crown=crown_x,hem=np.array(hem_curve))
    return dict(y=ys,z=zs,skin=head_x,crown=crown_x,hem=np.array(hem_curve)),shell,skin

def retuck(q,pocket):
    # Turn the packed edge in the tangent plane of the temple. The old
    # terminal had folded in the radial direction and sat outside the new crown.
    ys,zs=pocket['y'],pocket['z'];outer=pocket['crown'];skin=pocket['skin']
    def surface(table,y,z):
        iy=int(np.argmin(abs(ys-y)));iz=int(np.argmin(abs(zs-z)))
        v=table[iz,iy]
        if not np.isfinite(v):return None
        return v
    def smooth(x):
        x=np.clip(x,0,1);return x*x*(3-2*x)
    p=q.copy();n,m=p.shape[:2]
    inspected=[]
    for j in range(49,n):
        weight=smooth((j-50)/22);turn=smooth((j-51)/20)
        if weight==0:continue
        c=q[j].mean(0)
        for i,pt in enumerate(q[j]):
            u=i/(m-1)
            y=pt[1]+turn*(.043+.91*(pt[0]-c[0]))
            iz=int(np.argmin(abs(ys-y)));hem=pocket['hem'][iz]
            if not np.isfinite(hem):continue
            # Approach from below the free lower border; only then rise
            # into the space between the brow wrap and the rider's temple.
            route=smooth((j-63)/12)
            h=hem-.085+.035*(u-.5)+route*(.16+.29*u)
            z=(1-turn)*pt[2]+turn*h
            sk=surface(skin,y,z)
            oc=surface(outer,y,z)
            if sk is None:continue
            if oc is None:
                # Immediately beneath the hem, align with the opening,
                # before travelling upward under that same existing turn.
                oc=surface(outer,y,hem+.024)
            if oc is None:continue
            usable=max(.018,oc-sk-.024)
            x=sk+.010+(.18+.65*u)*usable
            p[j,i]=((1-weight)*pt[0]+weight*x,y,z)
            if j==n-1:inspected.append((float(u),float((oc-.012)-p[j,i,0]),float(p[j,i,0]-sk)))
    return p.astype('f'),inspected
