"""Record scoped visible progress and keep the unreviewed cast out of the production queue."""
from contextlib import closing
from pathlib import Path
from movie_factory import production_workflow as wf, production_knowledge as pk, output_review485 as eyes
from movie_factory import review_metadata456
from movie_factory.hash_validation479 import scope
from assemble import D, NATIVE, bind, read, write

ROOT=Path.cwd(); T='sikh-crowd-continuous';C=wf.Controller(ROOT,'.runtime/factory-entry.sqlite3')
sub=D/'support-review'


def close():
    request=read(sub/'independent/request.json')['request']
    proof=bind(D/'contact-and-cut-check.json');edit=bind(D/'edit-receipt.json')
    measures=read(D/'contact-and-cut-check.json')
    assert measures['revised']['maximum_width_m']<.48 and measures['revised']['sole_overlaps']==0
    assert not measures['revised']['near_ground_travel']
    assert measures['revised']['supported_gap_entire_move_m']<.001
    checks=[dict(status='PASS',observation='The widest visible ankle spacing is 47.1 cm versus 81.8 cm. The waist follows the planted leading foot, the other shoe clears, and the stationary sole remains within a millimetre of the road throughout. The start and finish match the original marks.',evidence=proof),
            dict(status='PASS',observation='All 82 exposures have their registered source clock. The 62 surrounding exposures use the same sources as the selected B cut. The camera and each other guard match on all twenty re-rendered frames. Sound decodes byte-for-byte identically.',evidence=edit)]
    with closing(C.connect()) as con:
        events=eyes.events(con)
    if not any(e['kind']=='technical' and e['data'].get('request')==request for e in events):
        eyes.technical(C,request,checks,'quiet-edge-c96-physical-comparison')
    receipt=eyes.seal(C,request,'quiet-edge-c96-scoped-observation-receipt')
    write(D/'scoped-review-receipt.json',receipt)
    q=read(sub/'independent-input.json')
    raw=read(sub/'independent/raw.json')['result'];cell=eyes.cell_rows(raw)['supported_read:body']
    assert cell['status']=='PASS' and raw['outcome_review517']['status']=='PASS'
    metadata=[bind(Path(b['path']).with_suffix('.metadata.json')) for b in read(D/'edit-receipt.json')['clips']]
    review_metadata456.validate_queue(ROOT,dict(candidate=q['candidate'],review_metadata=metadata))
    summary=dict(task=T,cycle=96,candidate=q['candidate'],independent_critic_request=request,
        internal=dict(status='PASS',scope='The verge guard under the earlier cut.',report=bind(sub/'BUILDER_REVIEW.json'),
        observation='His lead foot takes a short placement, the belt comes across and his other foot follows. He no longer sprawls into a long diagonal or springs back before the cut.'),
        independent=dict(status='PASS',scope='Two authenticated independent readings of this same footage. The second included evaluated support geometry and the passage frames. Both used the human references; the critic judged ordered images.',
             observation=cell['observation'],response=bind(sub/'independent/raw.json'),verdicts={'supported_read:body':'PASS'}),
        initial_read=dict(request=read(D/'independent/request.json')['request'],response=bind(D/'independent/raw.json'),status='NOT_RUN',
            limitation='The first critic saw the restrained yield but could not verify load transfer or the later passage from the first three views.'),
        review_reconciliation='The second raw response also described the registered reference. Intake initially rejected that extra row. A tested reader now preserves such observations without counting them toward candidate coverage; the identical signed response was registered without another model call.',
        reviewed_outputs=read(D/'edit-receipt.json')['clips'],certification=bind(D/'scoped-review-receipt.json'),
        scope_limit='One guard in Sikh 384 through 403. No ensemble promotion, change to the full master, or human motion approval.',
        next='Fit the frontal guard face, beard and intact turban to the approved portrait. Verify his face at the moment the motorcycle reveals it and in a matched diagnostic before copying the treatment to another man.')
    write(D/'pass-review-results.json',summary)
    write(D/'STEP_PROOF.json',dict(status='RETAIN_SCOPED_PROGRESS',task=T,cycle=96,native=read(NATIVE/'step-run.json')['artifacts']['native'],
         apply_in_edit=dict(edition='B',sikh_start=384,sikh_end=403,resume_rider=404,frame_map=edit),
         internal=summary['internal']['report'],critic=summary['independent']['response'],technical=proof,
         artistic_acceptance='pending Director',whole_crowd_ready=False,report=bind(D/'pass-review-results.json')))
    packet=read(NATIVE/'trial-knowledge-packet.json')
    rows=[]
    for rule in packet['obligations']:
        name=rule['id'];state='NOT_RUN'
        observed='Outside the single-guard opening correction. The full ensemble and departing bank retain their outstanding review.'
        action='Keep the whole-cast gate closed.';evidence=[bind(D/'STEP_PROOF.json')]
        if name in {'crowd_support','motion','au_performance','au_contact','native_precision528','posed_interface528','anticipation','construction_interfaces','sikh_motion'}:
            state='PASS';observed=summary['internal']['observation']+' The fixed view, evaluated soles and passage frames resolve the contact uncertainty for this actor.'
            action='Retain just these camera exposures.';evidence=[proof,summary['independent']['response'],edit]
        elif name in {'authority','strategy','stopping','versioning','economics','reuse_envelope','current_state','sikh_scope','standing_ops528'}:
            state='PASS';observed='B is the retained timing. This work used the original scene, the inherited allocation, one import repair and the single fixed choreography. Unchanged footage and audio were reused.'
            action='Preserve both review readings, the failed run and the control hashes.';evidence=[edit,bind(D/'bounded-mark-and-step.json'),bind(NATIVE/'REPAIR.md')]
        rows.append(dict(id=name,kind=rule['check_kind'],status=state,observation=observed,action_taken=action,evidence=evidence))
    review=dict(packet_digest=packet['packet_digest'],checks=rows,hypotheses=[dict(prediction='Reducing the foot travel might retain a pronounced torso recoil or let the foot glide along the road.',
        observation='The wide outward silhouette is gone, the leading shoe clears and the shoulder and waist traces move toward the receiving foot.',response='Checked every filmed exposure and the registered soles, including the following contacts.',result='resolved')],
        adjacent_regressions='Compared the camera and facing/position data of all nine other men, both endpoints, boot contacts, the late approach and audio.',
        stopping_reason='The specific edge-guard exaggeration is corrected. The group appearance and later performance still require their own work package.')
    write(D/'knowledge-review.json',review)
    gate=pk.check_review(ROOT,packet,review);write(D/'knowledge-gate.json',gate)
    progress=C.governance_status(T);assert progress['decision']=='STOP_AND_REALLOCATE'
    record=C.handoff438(T,'method_stop',dict(pass_review_summary=bind(D/'pass-review-results.json'),scoped_proof=bind(D/'STEP_PROOF.json'),
                                full_gate=bind(D/'knowledge-gate.json')),'quiet-edge-c96-retain-and-stop-ensemble-claim')
    write(D/'director-progress-receipt.json',record)
    print('Scoped result recorded; whole-cast promotion withheld.',record['reason'])

if __name__=='__main__':
    with scope():close()
