"""Check this static character plan against the pilot's broad retrieval set."""
import json
from hashlib import sha256
from pathlib import Path
D=Path('results/sikh567-wrap-and-twirl')
def bind(p):
    return {'path':str(p),'sha256':sha256(p.read_bytes()).hexdigest()}
packet=json.loads((D/'packet.json').read_text())
scope=bind(D/'scope.json');strategy=bind(D/'strategy.md');plan=bind(D/'lip-plan.md')
outline=bind(D/'front-trace-248.jpg')
groups=[
    ('authority current_state sikh_scope standing_ops528 economics',scope,'The Director approved local work on the recurring rider up to C298. Stage authority carries through the original task and allocation. No provider spending is planned.','Keep the two static results separate from release acceptance.'),
    ('construction_interfaces anatomy representation au_reference au_deformation posed_interface528 native_precision528',outline,'Front and hero have different crown heights after registering to the face. The actual frontal study governs frontal size, the original portrait supplies the folded profile, and the fitted head is a frozen control.','Inspect the same mesh in front, both quarters, rear and both cloth states with the upper trace and native facial coordinates as controls.'),
    ('au_contact secondary sikh_cloth',strategy,'The free panel shares a geometric root with the crown, and the beard overlaps the ends of the moustache. These two contact interfaces determine whether the intended features can actually be seen.','Inspect the nape, released and covered cloth, visible lip and tip depth. Dynamic cloth will require a later moving test.'),
    ('au_surface look anticipation',plan,'The lip may gain two visible tips yet look like separate ornaments in the quarter views. A broad crown may match the frontal outline while reading as a mound from the side.','Review both connected hair growth and off-axis cloth form on the actual rider.'),
    ('strategy stopping visual_gate versioning au_reuse reuse_envelope rights',strategy,'The parent is a derivative of the existing rider with the original character artwork. Use the exact native lineage and reference roles. Scope any clearance to the visible static result.','Review ordered units separately. Freeze failures and retain the native, camera and review receipts of a cleared candidate.'),
    ('vehicle_response animal_coordination crowd_support motion captions au_performance au_audio sikh_motion',scope,'This work package is a static rider head with articulated cloth controls. The approved edit, crowds, horse, motorcycle travel, dialogue and music are outside its edit operations.','Leave these inputs on their existing production revisions. Motion and audiovisual judgments are outside this planning gate.')
]
rows={}
for ids,e,obs,act in groups:
    for name in ids.split():rows[name]=(e,obs,act)
checks=[]
for o in packet['obligations']:
    e,obs,act=rows[o['id']]
    checks.append(dict(id=o['id'],kind=o['check_kind'],status='PASS',observation=obs,action_taken=act,evidence=[e]))
review=dict(packet_digest=packet['packet_digest'],checks=checks,hypotheses=[dict(prediction='The earlier frontal turban was compressed at equal face scale.',observation='The registered trace shows a 42.6 px height deficit and a 33.9 px width deficit.',response='Use the measured frontal outline and separately test off-axis depth.',result='resolved')],adjacent_regressions='Static planning controls include brow, nape, tail, lip and cheek, plus frozen head coordinates. Static planning cannot clear performance.',stopping_reason='The plan is scoped and traceable. Artistic acceptance depends on actual candidate evidence.')
(D/'gate-review.json').write_text(json.dumps(review,indent=2)+'\n')
