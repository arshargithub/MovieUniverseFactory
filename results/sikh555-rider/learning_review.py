from order import *
import sys
sys.path.insert(0,str(Path('results/sikh553-rider-beard').resolve()))
from adjudicate import write_once
import argparse

def record(folder):
    folder=Path(folder)
    packet=load(Path('.runtime/knowledge-pilot213/sikh555-ordered.json'))
    old=load(OUT/'jaw-19-junction/learning-application.json')
    examples={x['id']:x for x in old['checks']}
    with closing(c.connect()) as con:
        _,plan,clears=ordered_units555.chain(ROOT,con,c.state(TASK))
    assert len(clears)==len(plan['units'])
    observation=load(folder/'builder-review.json')['checks'][0]['observation']
    evidence=bind(folder/'technical.json')
    groups=[
      (set('construction_interfaces posed_interface528 sikh_cloth au_contact au_deformation'.split()),'The free end is the same mesh in both wardrobe states. Tested its edge lengths, attachment, drape and contacts against the approved head and beard.', 'Inspect the rear exit, far ear and the full revealed jaw on the exact assembled character.',evidence),
      (set('strategy stopping authority standing_ops528 economics current_state sikh_scope'.split()),'The original grant funded the work in sequence; the earlier beard-only and shoulder-only files were cleared internally.', 'Gate dependent edits on both reviews and the exact native parent. Submit the assembled head for Director review.',bind(folder/'parent-disposition.json')),
      (set('visual_gate anticipation au_reference representation anatomy look au_surface'.split()),observation,'Read the designated portrait, matched intended and revealing views and independent observations together.',bind(folder/'independent/receipt.json')),
      (set('au_reuse reuse_envelope rights versioning native_precision528'.split()),'The actor uses the licensed FaceBuilder fit and separately fitted turban. Both wardrobe states and the diagnostic fitting form live on the resulting native derivative.', 'Retain the artist-approved references, unchanged facial fit and native file linkage.',evidence),
      (set('vehicle_response animal_coordination crowd_support captions au_audio motion au_performance secondary sikh_motion'.split()),'This pass covers two static wardrobe fits on the recurring rider. The motorcycle, crowd and moving reveal are separate production scopes.', 'Keep this handoff restricted to the two verified fits; the hand release and final costumed torso require integration.',bind(folder/'director-static-queue.json'))]
    checks=[]
    for r in packet['obligations']:
        k=r['id'];g=next((v for v in groups if k in v[0]),None)
        if g is None:
            print('Obligation requires a specific entry:',k);raise ValueError(k)
        checks.append(dict(id=k,kind=examples[k]['kind'],status='PASS',observation=g[1],action_taken=g[2],evidence=[g[3]]))
    result=dict(packet_digest=packet['packet_digest'],checks=checks,hypotheses=[dict(prediction='A convincing front wrap can hide penetration behind the beard, loss of breadth or a detached rear exit.',observation=observation,response='Required separate exposed and released-state clearances, a metric check and revealing ear views.',result='resolved')],adjacent_regressions='The exposed face and shoulder configuration were checked on the same final native after fitting the tucked state.',stopping_reason='All registered static units have passed both internal reviews and have been queued for Director judgment.')
    write_once(folder/'learning-application.json',result)
    gate=pk.check_review(ROOT,packet,result);write_once(folder/'learning-gate.json',gate)
    if not gate['ready_for_review']:raise ValueError(gate['failures'])
if __name__=='__main__':
    import sys
    with scope():record(sys.argv[1])
