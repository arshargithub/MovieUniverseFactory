"""Record the audited core-body topology without importing third-party accessories."""
from pathlib import Path
import hashlib,json
d=Path('results/sikh575-body')
obj=Path('/Users/adisharma/Library/Application Support/Blender/5.2/extensions/user_default/mpfb/data/3dobjs/base.obj')
group='';faces=[];vertices=0
for line in obj.read_text().splitlines():
    if line.startswith('g '):group=line.split()[1]
    elif line.startswith('v '):vertices+=1
    elif line.startswith('f ') and group=='body':faces.append([int(v.split('/')[0])-1 for v in line.split()[1:]])
assert 10000<len(faces)<19000 and vertices==19158
def dig(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
out=d/'body-faces.json';out.write_text(json.dumps(faces,separators=(',',':')))
names=['.runtime/art-direction/series01-sikh264/proof-01/male-base.blend','.runtime/art-direction/series01-sikh265/candidate-04/character.blend','.runtime/art-direction/sikh575-human-base-meshes-v1.4.1.zip','.runtime/art-direction/sikh575-donors/human_base_meshes_bundle.blend']
assets={p:dig(p) for p in names}
(d/'source-register.json').write_text(json.dumps(dict(core_body=dict(vertices=vertices,body_faces=len(faces),face_index_digest=dig(out),obj_digest=dig(obj)),assets=assets,selected_objects=['Sikh265 coherent MPFB male','Sikh265 coherent MPFB male.rig'],rights=dict(mpfb='https://static.makehumancommunity.org/mpfb/faq/can_i_sell_models.html',studio='https://projects.blender.org/blender/blender/commit/4c4293010c2e21122b54681cd22556b727efbb11')),indent=2)+'\n')
print(len(faces),dig(out))
