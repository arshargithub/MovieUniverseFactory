from retained import *
from measure_dress import close
from movie_factory import output_review485 as eyes
with scope():
    close('waves-fit',23,'Lower curls form a distinct transverse band with exposed card roots. The candidate fails portrait continuity at normal distance. Retain C21, not C23.',extra=('reveal',))
    d=D/'retained-cheek';read=d/'independent';rsp=bind(read/'raw.json');r=load(rsp['path'])['result']
    receipt=load(read/'receipt.json');w=r['outcome_review517'];q=load(d/'independent-input.json')
    g=c.governance_status(TASK)
    assert receipt['visual_verdict']=='FAIL' and g['spent']==23
    internal='The C21 cheek blends more gradually on the matched oblique. The overall beard hem remains a solid shelf. C23 has a conspicuous band of curls and was rejected. The rear strip is physically joined but has insufficient released length for an ordinary cloth unwrap.'
    report=dict(task=TASK,cycle=23,asset_cycle=21,candidate=q['candidate'],internal=dict(status='PARTIAL',observation=internal,report=bind(d/'builder-review.json')),
       independent=dict(status='FAIL',verdicts={k:v['status'] for k,v in eyes.cell_rows(r).items()},scope=receipt['domain'],observation=w['observation'],wider=w,response=rsp),
       independent_critic_request=receipt['request'],independent_receipt='observations',independent_response=rsp,builder=bind(d/'builder-review.json'),production_approved=False)
    write_once(D/'reviews.json',report)
    packet=load(D/'packet.json')
    checks=load(OUT/'jaw-19-junction/learning-application.json')['checks']
    qa=bind(D/'reviews.json');cloth=bind(D/'rear-cloth-inspection.json');tech=bind(d/'technical.json')
    for row in checks:
        k=row['id']
        if k in ('motion','au_performance','au_deformation','au_contact','sikh_cloth','sikh_motion','secondary','construction_interfaces','posed_interface528'):
            note='Same cloth is present in both still endpoints, but its measured 3-D centerline length changes by a factor of 3.24. Moving release remains open.'
            action='Inspect shared mesh boundary and both rear states. Withhold motion production use.'
            ev=cloth
        elif k in ('vehicle_response','animal_coordination','crowd_support','captions','au_audio'):
            note='Head and static cloth inspection only. These other sequence elements were not modified or reviewed.'
            action='Keep independent sequence claims out of the deliverable.'
            ev=tech
        elif k in ('reuse_envelope','au_reuse','native_precision528','versioning','authority','standing_ops528','economics','rights'):
            note='The original fitted head is preserved. The new cheek groom was saved in its own local packed copy. The grant now totals 150. No additional provider purchase.'
            action='Verify source and retained copy hash, keep failed trial and separate method stop.'
            ev=bind(D/'native-retained.json')
        else:
            note='The director portrait governs broad weathered wavy growth. Builder rejected the added lower layer. The independent critic also caught rigid horizontal edges on both cheeks of the retained version.'
            action='Retain only developmental native progress and separate the static and motion claims. Do not promote.'
            ev=qa
        row.update(observation=note,action_taken=action,evidence=[ev])
    app=dict(packet_digest=packet['packet_digest'],checks=checks,hypotheses=[dict(prediction='A plausible frontal wrap could conceal a physically short tail.',observation='Actual change in material centerline and the rear-angle images establish the problem.',response='Withheld the cloth transition and explicitly recorded the length defect.',result='resolved')],adjacent_regressions='Kept original head rest vertices; matched two-state cloth hashes across C21 and C23. Lower-hair cards degraded the jaw and were withheld.',stopping_reason='Scoped three-trial method ended. Open visual problems and physically inconsistent cloth prevent handoff as production ready.')
    write_once(D/'learning-application.json',app)
    gate=pk.check_review(ROOT,packet,app);write_once(D/'learning-gate.json',gate)
    summary=dict(task=TASK,cycle=23,retained=bind(D/'native-retained.json'),scope='Static beard and rear-cloth diagnostic',spent=g['spent'],remaining=g['remaining'],method=g['decision'],review=qa,cloth=cloth,open=['Moustache-to-cheek ribbon edge','Continuous lower beard','Equal material length through reveal'],next='Keep C21. Isolate upper-lip sheet from actual cheek fibres in both obliques. Replace visible wing with roots that follow cheek, then test guide curves through whole lower jaw. Stop adding a different hair surface at mid-length. For cloth, preserve the tied crown and fit the same measured material length to both states and the shoulder before moving reveal.')
    write_once(D/'outcome.json',summary)
    evidence=dict(pass_review_summary=qa,scoped_proof=bind(D/'outcome.json'),full_gate=bind(D/'learning-gate.json'))
    write_once(D/'handoff.json',c.handoff438(TASK,'method_stop',evidence,'sikh553-three-result'))
    print(gate['ready_for_review'],g['spent'],g['remaining'])
