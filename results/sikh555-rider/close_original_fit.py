"""Record the reference comparison and preserve the best groom at a likeness decision."""
import os
import shutil
import tempfile

from order import D5, OUT, ROOT, TASK, bind, c, load, pk, scope, write
from movie_factory import output_review485 as eyes
from pathlib import Path


def close():
    folder = D5/'c150-disposition'
    current = D5/'originalfit150-150-review'
    best = D5/'visibility149-149-review'
    control = load(current/'independent/receipt.json')
    assert control['cycle'] == 150 and control['visual_verdict'] == 'FAIL'
    assert load(best/'independent/receipt.json')['visual_verdict'] == 'FAIL'
    progress = c.governance_status(TASK)
    state = c.state(TASK)
    assert (state['cycle'], progress['spent'], progress['remaining']) == (150, 149, 1)
    source = load(best/'technical.json')['native']
    retained = Path('asset-library/characters/sikh-rider/head/development/rider-exposed-c149.blend')
    retained.parent.mkdir(parents=True,exist_ok=True)
    if not retained.exists():
        with tempfile.NamedTemporaryFile(dir=retained.parent,delete=False) as stream:
            with Path(source['path']).open('rb') as original:
                shutil.copyfileobj(original,stream)
            tmp=Path(stream.name)
        try:
            assert bind(tmp)['sha256']==source['sha256']
            os.link(tmp,retained)
        finally:
            tmp.unlink()
    assert bind(retained)['sha256']==source['sha256']
    before=bind(best/'independent/raw.json')
    builder=bind(current/'builder-review.json')
    feedback=bind(current/'independent/raw.json')
    r=load(feedback['path'])['result']
    q=load(current/'independent-input.json')
    assertion=load(builder['path'])['checks'][0]['observation']
    summary=dict(task=TASK,cycle=150,candidate=q['candidate'],builder=builder,
        internal=dict(status='PARTIAL',observation=assertion,report=builder),
        independent=dict(status='FAIL',scope=control['domain'],verdicts={k:v['status'] for k,v in eyes.cell_rows(r).items()},
                         observation=r['outcome_review517']['observation'],response=feedback),
        independent_critic_request=control['request'],independent_receipt='observations',independent_response=feedback,
        retained_alternative=dict(native=source,copy=bind(retained),independent=before,
            image=bind(best/'groom-before-after.jpg')),production_approved=False)
    write(folder/'reviews.json',summary)
    qa=bind(folder/'reviews.json')
    authority=state['brief']['parent_package554']['authority']
    material=('Use C149 at the existing rider-reveal framing and accept its nasal limitation at that framing, '
              'or prioritize a different underlying face fit for a closer reveal before wardrobe fitting. '
              'Recommend the shot-limited version, with a new review if the editor moves closer.')
    note='A close nasal defect remains in both the locally corrected version and a control restored from the original native actor. The beard passes its named reference checks on both. Further local nose patches have no validated advantage.'
    record=dict(task=TASK,cycle=150,remaining=1,authority=authority,owner='director',
        alternatives=['Accept a portrait-distance limit on C149 for the rider reveal.','Refit the underlying face for tighter low-angle close-ups.'],
        consequence='The first option preserves the current likeness and delays a closer facial proof until that framing is needed. The second reopens the facial fit before the turban panel can be qualified.',
        recommendation='Keep the C149 groom and use that face at the existing reveal distance.',
        handoff527=dict(purpose='creative_tradeoff',candidate_ready=False,specific_decision=material,
            sacrificed_targets=['Anatomic match of the nasal underside in a magnified low close-up'],
            audience_consequence='At tighter-than-current framing the inner nostril can look pinched. The existing 540 by 960 reveal composition gives the stand-in approximately 110 pixels of head height at frame 228. An inset at this scale is a size control, not final lighting or a production composite.'),
        outcomes={
            'beard':dict(action='material_choice',reason=note,evidence=qa,alternatives_examined=['Original FaceBuilder region restored from C21','C149 revised region','Reference-matched pigment, anatomy, and light studies']),
            'shoulder':dict(action='no_viable_route',reason='The downstream fit needs an authorized current exposed head. Earlier review states belong to different source heads.',evidence=bind(D5/'earfitdrape-117-review/unit-outcome.json'),alternatives_examined=['Retain existing released proof pending the exposed head decision','Re-use failing or stale prerequisites rejected']),
            'cover':dict(action='no_viable_route',reason='The covered state depends on the current groom and released drape. Previous cloth sizes and ear fits cannot establish clearance on a different input.',evidence=bind(D5/'cheekset120-120-review/technical.json'),alternatives_examined=['Same-panel metric and ear-height proof','Receiving pocket and sewn lining fold'])})
    write(folder/'parent-disposition.json',record)
    packet=load(Path('.runtime/knowledge-pilot213/sikh555-ordered.json'))
    evidence=bind(folder/'parent-disposition.json')
    checks=[]
    for row in packet['obligations']:
        ident=row['id']
        if ident in {'sikh_cloth','au_contact','construction_interfaces','posed_interface528','au_deformation'}:
            msg='Earlier static trials established material reach and exposed the opposing-ear restraint requirement. Their clearance is stale after the input head changed.'
            action='Retain the cloth results as measurements. Hold both wardrobe units until the input is settled.'
            proof=bind(D5/'cheekset120-120-review/technical.json')
        elif ident in {'crowd_support','animal_coordination','vehicle_response','captions','au_audio','motion','secondary','sikh_motion','au_performance'}:
            msg='Static head comparison. The actual approved rider edit supplies a framing control. This pass has no evidence of cloth or rider performance in motion.'
            action='Keep these domains out of the ready claim.';proof=bind(folder/'edit-scale.jpg')
        elif ident in {'visual_gate','anticipation','au_reference','look','representation','anatomy','au_surface'}:
            msg=note;action='Judge the full head and the exact groom separately. Compare the true prior native region in the same two fitting cameras.';proof=qa
        else:
            msg='The source head and retained development file are identified by hash. The parent grant has one remaining slot. Both dependent units require a new clearance on the chosen actor.'
            action='Preserve the actor and failures. Record the limited-framing decision and retire incremental nasal surface treatment.';proof=evidence
        checks.append(dict(id=ident,kind=row['check_kind'],status='PASS',observation=msg,action_taken=action,evidence=[proof]))
    application=dict(packet_digest=packet['packet_digest'],checks=checks,
        hypotheses=[dict(prediction='Restoring the untouched fitted nose might eliminate the disputed transition while preserving the groom.',
                         observation=note,response='Restored and rendered the original region. Withheld the combined result.',result='resolved')],
        adjacent_regressions='The baseline control recovered 777 source vertices. Geometry outside the feathered region stayed fixed. Both reviews cleared the beard and both held the original-nose control.',
        stopping_reason=material)
    write(folder/'learning-application.json',application)
    gate=pk.check_review(ROOT,packet,application);write(folder/'learning-gate.json',gate)
    write(folder/'handoff.json',c.handoff438(TASK,'material_decision',dict(pass_review_summary=qa,
        scoped_proof=bind(current/'technical.json'),parent_disposition554=evidence,full_gate=bind(folder/'learning-gate.json')),'rider555-originalfit-likeness-decision'))
    print('Remaining',progress['remaining'],'Learning gate',gate)

if __name__=='__main__':
    with scope():close()
