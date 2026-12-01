"""Close the rolled crest and form the hanging panel's oblique turn above its hem."""
import json
from pathlib import Path
import numpy as np

def build(out,root,parent,control,h):
    import bpy
    h.checked(parent,'49146e52250ddd241d46fe9f6ee3fb44a33129d6f6460e6e997659f6aa89db36')
    path=root/'results/sikh567-wrap-and-twirl/crest-and-fall.npz';h.checked(path,'25a838261973c1e985109f3488d124dfa45145628e00e36236604c9359bd11ea')
    camfile=root/'.runtime/factory-native/sikh552-rider-face-turban-c269-visible567-left/frames.json'
    cam=np.array(json.loads(camfile.read_text())['frames'][0]['camera_matrix']);ux,up,eye=cam[:3,0],cam[:3,1],cam[:3,2];scale=174.82
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    obj=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'];mesh=obj.data;keys=mesh.shape_keys.key_blocks;N=175*321
    src=np.array([v.co[:] for v in keys[0].data]);old=src[:N].reshape(175,321,3)[:,:320];study=np.load(path,allow_pickle=False)
    shift=study['shift'];grid=old+shift;full=np.concatenate([shift,shift[:,:1]],axis=1)
    seam=grid[0,82:93];anchor=seam.mean(0);cover=keys['Cover tucked above left ear']
    covered=np.array([v.co[:] for v in cover.data[N:]]).reshape(77,11,3);covered_width=np.linalg.norm(np.diff(covered,axis=1),axis=2)
    def ease(v):
        t=np.clip(v,0,1);return t*t*(3-2*t)
    specs=study['tail'];x0=(specs[0,0]+specs[0,1])/2;y0=specs[0,2];t=np.linspace(0,1,78);rows=[seam]
    across=np.linspace(-.5,.5,11);reverse=(seam[-1]-seam[0])@ux<0
    for i,(l,r,y) in enumerate(specs[1:],1):
        v=t[i];width=(r-l)/scale;center=anchor+ux*((r+l)/2-x0)/scale-up*(y-y0)/scale
        center+=eye*(.027*np.sin(v*np.pi)-.15*np.exp(-((v-.67)/.13)**2))
        # One side folds over the other on a diagonal, changing direction
        # sharply near the lower third and closing into a pinched terminal tip.
        phase=.66-.10*across;pinch=np.exp(-((v-phase)/.056)**2)
        px=across*width-.095*pinch*np.sin((across+.55)*np.pi)
        pz=.065*np.cos(2*np.pi*(across+.22))*ease((v-.81)/.19)+.072*pinch
        length=covered_width[i-1][::-1] if reverse else covered_width[i-1]
        dd=np.sqrt(np.maximum(.000035,length**2-np.diff(px)**2-np.diff(pz)**2))
        signs=np.where(np.cos(np.pi*(2.75*(across[:-1]+.55)+.40*np.sin(3*v)))>=0,1.,-1.)
        depth=np.r_[0.,np.cumsum(signs*dd)];depth-=depth.mean()
        line=center+px[:,None]*ux+pz[:,None]*up+(.77*depth+.09*pinch)[:,None]*eye
        if reverse:line=line[::-1]
        w=ease(v/.14);rows.append((seam+center-anchor)*(1-w)+line*w)
    released=np.array(rows[1:]).reshape(-1,3)
    for key in keys:
        arr=np.array([v.co[:] for v in key.data],'f');arr[:N]+=full.reshape(N,3)
        if key==keys[0] or np.max(abs(arr[N:]-src[N:]))<.0001:arr[N:]=released
        key.data.foreach_set('co',arr.ravel())
    mesh.vertices.foreach_set('co',np.array([v.co[:] for v in keys[0].data],'f').ravel());mesh.update()
    strip=bpy.data.objects['Pagg | registered upper rear fold'].data
    aa=np.array([v.co[:] for v in strip.vertices]).reshape(175,320,3)
    # Bury only the thick upper lip of the old rear overlay into the source-
    # coloured cloth. Preserve its raised lower edge as an actual overlap.
    amount=ease((grid[:,:,2]-1.37)/.37)[:,:,None]
    aa=aa+shift+(grid-(aa+shift))*.89*amount;strip.vertices.foreach_set('co',aa.astype('f').ravel());strip.update()
    cap=bpy.data.objects['Pagg | folded top return'].data
    cap.vertices.foreach_set('co',np.vstack([grid[-1],grid[-1].mean(axis=0)+[0,0,.004]]).astype('f').ravel());cap.update()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(parent=parent.parent.name,crest_closed=True,shoulder_pinched_turn=True)
    np.savez_compressed(out/'worn-surface.npz',grid=grid.astype('f'),released=np.array(rows).astype('f'))
    bpy.context.view_layer.update();h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy));h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
