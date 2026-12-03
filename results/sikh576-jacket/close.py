"""Record what the two static garment poses and their reverse views established."""
from pathlib import Path
import hashlib
import json
import sys

sys.path.insert(0, 'results/sikh565-crown')
import produce as p

folder = Path('results/sikh576-jacket')
candidate = folder / 'c339'
packet = p.load('.runtime/knowledge-pilot213/sikh576-jacket.json')
checks = []
def row(status, action, observation, *files):
    return dict(status=status, action_taken=action, observation=observation,
                evidence=[p.bind(path) for path in files])
source = row('PASS', 'Checked the garment and donor provenance.',
             'The male body and rig are CC0. The modified shirt requires author credit.',
             folder/'CREDITS.md', folder/'boho-source.json', 'results/sikh575-body/source-register.json')
framing = row('PASS', 'Read back both source camera matrices and four independently rendered images.',
              'The two retained motorcycle cameras show the seated pose at 13 and the ear reach at 208.',
              candidate/'verification.json')
authority = row('PASS', 'Routed the request to the existing rider task.',
                'The authorized work tests a local costume derivative in two poses.', folder/'route.json')
appearance = row('FAIL', 'Compared the frozen approach, ear reach, opposite and back views with the illustrated rider.',
                 'The sleeve can bend to the far ear. The raised shoulder reads as an overhanging shell, the strap broadens on the back and the nape exposes an angular seam.',
                 candidate/'findings.json', candidate/'independent/receipt.json', candidate/'independent/raw.json')
other = row('NOT_RUN', 'Kept the static wardrobe test separate from full-shot review.',
            'These four stills provide no continuous-motion, release-simulation or soundtrack evidence.',
            candidate/'verification.json')
for rule in packet['obligations']:
    key = rule['id']
    if key in ('rights','economics'): result = source
    elif key in ('authority','standing_ops528','current_state'): result = authority
    elif key in ('versioning','strategy','reuse_envelope','au_reuse'): result = framing
    elif key in ('posed_interface528','construction_interfaces','sikh_cloth','review','visual_gate',
                 'au_contact','au_reference','au_surface','anticipation','look','anatomy'): result = appearance
    else: result = other
    checks.append(dict(id=key, kind=rule['check_kind'], **result))
p.write(folder/'evidence-review.json',dict(packet_digest=packet['packet_digest'],
    scope='Static dressed-rider proof. Wardrobe and dependent shamla are held.',
    checks=checks, hypotheses=[dict(prediction='Putting all layers on the same garment will keep the leather and shoulder coherent during the reach.',
    observation='The rear exposes a wide leather patch and a broken neck seam. The independent critic also found the shoulder shell and upper sleeve unconvincing.',
    response='Retire this shared-skin construction. Keep pose and body data as useful technical controls.',result='unresolved')],
    adjacent_regressions='The protected head mesh matches. The changing collar creates a newly visible gap at its lower boundary.',
    stopping_reason='Two rejected windows exhausted the registered construction method. No wardrobe or downstream cloth clearance.'))
with p.scope():
    state=p.c.state(p.TASK);progress=p.c.governance_status(p.TASK)
    assert progress['checkpoint']['action']=='reallocate'
    p.write(folder/'method-stop.json',dict(task=p.TASK,cycle=state['cycle'],last_rendered=339,
        reason='method_stop',remaining=progress['remaining'],checkpoint=progress['checkpoint'],
        critic=p.bind(candidate/'independent/receipt.json'),builder=p.bind(candidate/'builder-review.json')))
    prior = p.bind(candidate/'independent/receipt.json')
    desc = p.bind(folder/'disposition.md')
    options = ['Retain the illustrated layered costume and qualify separately draped shoulder cloth and leather.',
               'Simplify the approved silhouette to one plain tunic shoulder.',
               'A shot-specific pair of posed surfaces sacrifices reuse and leaves the moving interval unproved.']
    p.write(folder/'decision.json',dict(alternatives=options,recommendation=options[0],evidence=prior))
    rows = {}
    for name in [u['name'] for u in p.load(folder/'order.json')['units']]:
        if name == 'seated_jacket':
            action='no_viable_route'; reason='Registered shared-skin construction retired. Its approach and ear reach passed only positional checks. The approved recurring layered costume requires a new garment construction.'
        elif name in ('beard','crown'):
            action='integrated'; reason='Both are retained controls in the two pose diagnostics; no new identity approval is claimed.'
        else:
            action='external_blocker'; reason='Moving or resting cloth cannot be qualified on a collar and shoulder both reviewers withheld. Previous retired methods retain their failure history.'
        rows[name]=dict(action=action,reason=reason,evidence=prior,alternatives_examined=options)
    p.write(folder/'parent-disposition.json',dict(task=p.TASK,cycle=state['cycle'],remaining=progress['remaining'],
            authority=p.bind(folder/'director.txt'),outcomes=rows))
    p.write(folder/'stopped-reviews.json',dict(task=p.TASK,cycle=state['cycle'],
        internal=dict(status='NOT_RUN',observation='C340 never executed. The last rendered result, C339, failed wardrobe review.'),
        independent=dict(status='NOT_RUN',reason='There is no C340 image. The fresh independent C339 visual review was FAIL, on four views and the registered reference.'),
        last_rendered_cycle=dict(cycle=339,builder=p.bind(candidate/'builder-review.json'),independent=prior)))
    keys={'pass_review_summary':'stopped-reviews','decision':'decision','parent_disposition554':'parent-disposition','governance':'method-stop'}
    evidence={k:p.bind(folder/(v+'.json')) for k,v in keys.items()}
    p.write(folder/'stopped-handoff.json',p.c.handoff438(p.TASK,'method_stop',evidence,'jacket576-construction-stop'))
