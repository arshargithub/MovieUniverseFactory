"""Keep the full production claim held while preserving the scoped donor evidence."""
import hashlib,json
from pathlib import Path
folder=Path('results/sikh575-body')
p=json.loads(Path('.runtime/knowledge-pilot213/sikh575-body.json').read_text())
cycle=329
f=Path(f'results/sikh574-cloth/c{cycle}-pattern')
def bind(path):
    return {'path':str(path),'sha256':hashlib.sha256(Path(path).read_bytes()).hexdigest()}
def row(status,action,obs,*paths):return (status,action,obs,[bind(x) for x in paths])
rig=row('PASS','Audited native donor and original landmarks.','The existing skin and armature achieved the static seated pose, with bent elbows; the source asset and fallback are hash-pinned.',folder/'source-register.json',folder/f'fit-verification-{cycle}.json')
rights=row('PASS','Verified the core MakeHuman mesh and the official Blender asset register.', 'The body/rig only were selected; no old third-party hair or garment is imported.',folder/'source-register.json')
authority=row('PASS','Bound the Director instruction and continued the existing task.','Local reversible body fitting was admitted; source search and native work have separate routes.',folder/'fit-route.json',folder/'research-route.json')
shirt=row('FAIL','Checked shoulder, contact and original identity across native views and against the original photograph.', 'One coat polygon crosses the released panel; its full transition and clothing deformation remain unqualified.',f/'findings.json',folder/f'fit-verification-{cycle}.json')
other=row('NOT_RUN','Excluded from the static body and shoulder-fitting evidence.','Requires a different beat, production asset or evidence modality.',folder/'strategy.md')
checks=[]
for rule in p['obligations']:
    key=rule['id']
    selected=({'rights':rights,'economics':rights,'authority':authority,'standing_ops528':authority,'current_state':authority,'strategy':rig,'reuse_envelope':rig,'au_reuse':rig,'versioning':rig,'anatomy':rig,'anticipation':shirt,'posed_interface528':shirt,'construction_interfaces':shirt,'sikh_cloth':shirt,'review':shirt,'au_contact':shirt,'visual_gate':shirt,'look':shirt,'au_reference':shirt,'au_surface':shirt}.get(key,other))
    status,action,obs,ev=selected
    checks.append(dict(id=key,kind=rule['check_kind'],status=status,action_taken=action,observation=obs,evidence=ev))
out=dict(packet_digest=p['packet_digest'],scope='Technical donor selection with a failed garment trial. Full-shot gate held.',checks=checks,hypotheses=[dict(prediction='A coat cut on the neutral basis alone could include the donor face.',observation='C327 showed a blank face. The evaluated rest and posed neck cut removed it in C328 and C329.',response='Keep both limits and verify the retained face in the render.',result='resolved')],adjacent_regressions='Head coordinates match C307. Collar and shamla can still visibly intersect or hover.',stopping_reason='Static reach provides a basis to select the donor. The independently checked garment cannot qualify the complete dressed rider.')
(folder/'evidence-review.json').write_text(json.dumps(out,indent=2)+'\n')
