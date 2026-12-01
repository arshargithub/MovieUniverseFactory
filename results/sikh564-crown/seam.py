"""Inspect both saved key blocks using the source's exact contiguous float triplets."""
import json,subprocess
from pathlib import Path
import numpy as np

def measure(original,new):
    controls=json.loads((original.parent/'patch-evidence.json').read_text())['cloth_controls']
    poses={k:np.array(v,dtype='<f4').reshape(78,11,3) for k,v in controls.items()}
    seam=poses['Uncovered'][0]
    def inspect(path):
        hits=[];tails=set()
        keys={k:pose[1:3].tobytes() for k,pose in poses.items()}
        needle=seam[:3].tobytes()
        with subprocess.Popen(['zstd','-qdc',str(path)],stdout=subprocess.PIPE) as proc:
            carry=b''
            while data:=proc.stdout.read(4*1024*1024):
                chunk=carry+data
                start=0
                while (idx:=chunk.find(needle,start))>=0:
                    start=idx+len(needle)
                    if idx+seam.nbytes<=len(chunk):
                        values=np.frombuffer(chunk,dtype='<f4',count=33,offset=idx).reshape(11,3).copy()
                        if np.max(abs(values-seam))<.05:hits.append(values)
                for k,pattern in keys.items():
                    if pattern in chunk:tails.add(k)
                carry=chunk[-400:]
            if proc.wait():raise ValueError('Native decompression failed')
        assert hits and tails==set(poses)
        return np.stack(hits)
    src=inspect(original);dest=inspect(new)
    assert np.max(abs(src-seam))<1e-6
    change=np.linalg.norm(dest-seam[None],axis=2)
    return dict(maximum_root_change=float(change.max()),changed_indices=np.where(change.max(0)>1e-6)[0].tolist(),source_matches=len(src),candidate_matches=len(dest),both_stored_free_end_poses_verified=True)
