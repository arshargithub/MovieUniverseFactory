"""Register the documented rear winding to the visible surface, including the rear lap."""
import importlib.util,json,struct,zlib
from pathlib import Path
import numpy as np

def build(out,root,parent,control,h):
    import bpy
    h.checked(parent,'e0176bf42134d64d903a1c0467dc23136eb4b58a42f0ff55e350aa7794d3c6ea')
    source=root/'results/sikh567-wrap-and-twirl/rear-dye.npz'
    h.checked(source,'e53200a0f67d289ed2ed9e0a60af4d3b72e5f346f9c89bfb0ed80b8816e5c111')
    spec=importlib.util.spec_from_file_location('sampling',Path(__file__).with_name('sikh_rider_textile565.py'))
    g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    mesh=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'].data;n=175*321
    grid=np.array([v.co[:] for v in mesh.shape_keys.key_blocks[0].data[:n]]).reshape(175,321,3)
    d=np.load(source,allow_pickle=False);rgb=d['base'];rear=d['art'];ny,nl,nr,sy,sl,sr=[d[k] for k in ('ny','nl','nr','sy','sl','sr')]
    H,W=rgb.shape[:2];span=round(.8*W);u=np.arange(span)[None,:]/(span-1);s=174.82
    for start in range(0,H,40):
        v=np.arange(start,min(H,start+40))[:,None]/(H-1)
        x,y,z=g.sample(grid,320*u,174*(1-v)).transpose(2,0,1)
        px=384-s*(x+.000445);py=384-s*(.999861*(z-.06)-.01666*(y+.1712))
        height=np.interp(py,[ny[0],ny[-1]],[sy[0],sy[-1]])
        l=np.interp(py,ny,nl);r=np.interp(py,ny,nr);t=np.clip((px-l)/np.maximum(r-l,3),.006,.994)
        xx=np.interp(height,sy,sl)*(1-t)+np.interp(height,sy,sr)*t
        ref=g.sample(rear,xx,height).clip(0,125)
        angle=np.abs(np.arctan2(x,-(y+.08)));w=g.ease((angle-1.42)/.65)[:,:,None]
        base=rgb[start:start+len(v),:span].astype(float)
        rgb[start:start+len(v),:span]=np.round(base+w*(ref*.91+1.5-base)).clip(0,255)
    f=out/'rear-and-front-indigo.png'
    raw=b''.join(b'\0'+r.tobytes() for r in rgb)
    f.write_bytes(b'\x89PNG\r\n\x1a\n'+g.chunk(b'IHDR',struct.pack('>2I5B',W,H,8,2,0,0,0))+g.chunk(b'IDAT',zlib.compress(raw,5))+g.chunk(b'IEND',b''))
    tex=next(node for node in mesh.materials[0].node_tree.nodes if node.type=='TEX_IMAGE' and Path(node.image.filepath).name=='finish-dye.png')
    tex.image=bpy.data.images.load(str(f));tex.image.pack()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(rear_source='actual rear panel of the actor turnaround',dye_parent=parent.parent.name)
    bpy.context.view_layer.update()
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
