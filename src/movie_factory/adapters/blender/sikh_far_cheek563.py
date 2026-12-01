"""Fit the far edge shared by the upper coat and hanging hair in the opposite portrait."""
import json
import numpy as np


def fit(bpy,root,geometry):
    camera=root/'.runtime/factory-native/sikh552-rider-face-turban-c219-lowerattached562-right/frames.json'
    cam=np.asarray(json.loads(camera.read_text())['frames'][0]['camera_matrix'])
    scale=768/(3.82*1.15)
    rows=[442,453,463,475,489,507,527,549,574,594,618,638,658,680]
    outline=[245,244,238,232,227,222,219,216,212,211,214,221,239,267]
    changed={}
    for ob in bpy.context.scene.objects:
        if ob.hide_render or ob.type not in ('MESH','CURVE') or not ob.name.startswith('Beard |'):continue
        p,c=geometry.surface(ob);T=np.asarray(ob.matrix_world)
        world=p[:,:3]@T[:3,:3].T+T[:3,3]
        projected=(world-cam[:3,3])@cam[:3,:3]*scale
        x=384+projected[:,0];y=384-projected[:,1]
        edge=np.interp(y,rows,outline)
        weight=np.clip((y-447)/14,0,1)*np.clip((674-y)/22,0,1)
        # Move all layers together through a rounded envelope; retain spread
        # between surface points instead of clipping to a camera plane.
        displacement=weight*np.logaddexp(0,(edge-x+2)/5)*5*.86
        if displacement.max()<.15:continue
        p[:,:3]+=displacement[:,None]*np.linalg.solve(T[:3,:3],cam[:3,0])/scale
        geometry.assign(ob,p,c);changed[ob.name]=round(float(displacement.max()),2)
    return {'opposite_cheek563':changed}
