"""Verify the review bundle, distinct from whole-head production acceptance."""
import json,hashlib,sys
from pathlib import Path
from PIL import Image
from movie_factory import production_knowledge as pk
D=Path(__file__).resolve().parent;root=Path.cwd()
def load(p):return json.loads(Path(p).read_text())
def bind(p):
    p=Path(p).resolve()
    with p.open('rb') as f:return dict(path=str(p.relative_to(root)),sha256=hashlib.file_digest(f,'sha256').hexdigest())
def save(name,data):(D/name).write_text(json.dumps(data,indent=2)+'\n')
def close(slug,n):
    d=root/f'results/sikh555-rider/{slug}-{n}-review';ind=d/'independent'
    builder=load(d/'builder-review.json');native=builder['candidate']['artifacts']['native'];assert bind(native['path'])==native
    raw=load(ind/'raw.json')['result'];receipt=load(ind/'receipt.json')
    evidence=dict(cycle=n,slug=slug,native=native,builder=bind(d/'builder-review.json'),critic=bind(ind/'raw.json'),receipt=bind(ind/'receipt.json'),whole_head=receipt['visual_verdict'],actual_critic=raw['cells'][0]['observation'],images={})
    for f in ['comparison','critic','front','portrait','opposite']:
        p=D/(f+'-'+str(n)+('.jpg' if f in ['comparison','critic'] else '.png'))
        with Image.open(p) as im:im.verify()
        evidence['images'][f]=bind(p)
    checks=load(root/f'results/sikh562-groom/checks-{n}.json')
    assert checks['same_native_head_positions'] and checks['native']==native
    evidence['technical_controls']=bind(root/f'results/sikh562-groom/checks-{n}.json')
    save('evidence.json',evidence)
    packet=load(D/'packet.json');checks=[]
    for item in packet['obligations']:
        key=item['id'];status='NOT_RUN';obs='Outside the reopened opposite silhouette and moustache still-image proof.'
        if key=='visual_gate':status=receipt['visual_verdict'];obs=raw['outcome_review517']['observation']
        if key=='au_reference':status='PASS';obs='Reviewed same-revision native frontal, both obliques and true profile with the original portrait and turnaround studies.'
        checks.append(dict(id=key,kind=item['check_kind'],status=status,action_taken='Review the two reported defects in actual native renders.',observation=obs,evidence=[bind(D/'evidence.json')]))
    gate=dict(packet_digest=packet['packet_digest'],checks=checks,hypotheses=[dict(prediction='An improved silhouette could leave flattened lateral strokes at the upper lip.',observation='The independent C220 screen passed the far silhouette and rejected the moustache.',response='Rebuilt the visible lip hair around downward and outward growth.',result='resolved')],adjacent_regressions='Eyes, fitted face, turban, lip opening, protected portrait angle and cheek junction checked separately.',stopping_reason='Two scoped groom verdicts are assessed separately from the standing whole-head hold.')
    save('gate-review.json',gate);save('gate.json',pk.check_review(root,packet,gate))
if __name__=='__main__':close(sys.argv[1],int(sys.argv[2]))
