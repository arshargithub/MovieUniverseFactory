"""Preserve findings from the separate review and close the dressed receiving-step experiment."""
from contextlib import closing
from datetime import datetime,timezone
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,output_review485 as eyes
from movie_factory.hash_validation479 import scope
from movie_factory.experiment_ledger import Ledger
from movie_factory import experiment_ops as ops
from proof import D,read,write,bind

def main():
    controller=wf.Controller(Path.cwd(),'.runtime/factory-entry.sqlite3')
    task='sikh-crowd-continuous'; episode='quiet-pose114'
    verdict=read(D/'disposition.json')
    assert (D/'REVIEW.md').is_file()
    raw=read(D/'contact-critic/raw.json')['result']
    req=read(D/'contact-critic/request.json')['request']
    with closing(controller.connect()) as con:ev=eyes.events(con)
    records=[e for e in ev if e['kind'] in ('observations','observation_withheld') and e['data'].get('request')==req]
    rows=eyes.cell_rows(raw)
    if records and records[-1]['kind']=='observations':
        if not any(e['kind']=='technical' and e['data'].get('request')==req for e in ev):
            eyes.technical(controller,req,[dict(status='PASS',evidence=bind(D/'edit-check.json'),observation='Twenty native pictures separately verified inside two edits, all exterior pictures and audio packets preserved.')],'quiet-pose114-contact-technical')
        if not (D/'scoped-receipt.json').exists():
            write('scoped-receipt.json',eyes.seal(controller,req,'quiet-pose114-contact-seal'))
    packet_record=next(e['data']['packet'] for e in ev if e['kind']=='request' and e['data']['request']==req)
    wider=raw['outcome_review517']
    statuses={k:v['status'] for k,v in rows.items()}
    from movie_factory.pass_review import blocking
    flags=set(statuses.values())|{wider['status']}
    failed='FAIL' in flags or any(blocking(row) for row in rows.values()) or any(r.get('severity')!='optional' for r in wider.get('unlisted_findings',[]))
    independent=dict(status='FAIL' if failed else ('PASS' if flags=={'PASS'} else 'PARTIAL'),verdicts=statuses,scope=packet_record['domain'],observation=wider['observation'],wider=wider,response=bind(D/'contact-critic/raw.json'))
    if records and records[-1]['kind']=='observation_withheld':
        independent['registration']='REVIEW485_UNSEEN_CANNOT_PASS'
    checks=read(D/'all-checks.json')
    assert len(checks['exposures'])==20 and all(checks['criteria'].values())
    write('BUILDER_REVIEW.json',dict(task=task,cycle=114,candidate=packet_record['candidate'],
        checks=[dict(criterion='supported_read:body',status=verdict['internal'],observation=verdict['support_observation'],evidence=[bind(D/'all-twenty-poses.jpg'),bind(D/'weight-comparison.jpg'),bind(D/'isolated-transfer.jpg'),bind(D/'all-checks.json')])],
        scope='Sampled and consecutive visual poses, ground contact, cast, props and the cut. Director full-speed audiovisual judgment is pending.',
        report=bind(D/'REVIEW.md'),edit=bind(D/'edit-check.json')))
    review=dict(task=task,cycle=114,candidate=packet_record['candidate'],dressed_step=verdict,independent=independent,
        internal=dict(status=verdict['internal'],observation=verdict['support_observation'],report=bind(D/'BUILDER_REVIEW.json')),
        initial_critic=bind(D/'native-size-critic/raw.json'),supplement=bind(D/'additional-review-evidence.json'),
        independent_critic_request=req,
        independent_receipt=records[-1]['kind'] if records else 'unregistered',
        independent_response=bind(D/'contact-critic/raw.json'),builder=bind(D/'REVIEW.md'),
        edit=bind(D/'edit-check.json'),checks=bind(D/'all-checks.json'),human_playback='PENDING',
        production_approved=False)
    write('review-result.json',review)
    packet=read(D/'trial-knowledge-packet.json')
    checks=[]
    for r in packet['obligations']:
        kind=r['check_kind'];key=r['id']
        status='NOT_RUN';desc='Outside the receiving-step proof.';e=[bind(D/'review-result.json')]
        if kind=='technical':
            status='PASS';desc='All twenty new projections, registered ensemble pose values, both edited film clocks, preserved audio packets and every surrounding decoded picture were verified.';e+=[bind(D/'edit-check.json'),bind(D/'all-checks.json')]
        elif kind=='process':
            status='PASS';desc='The reference, original and revised receiving step, source controls and the separate critic result are documented.';e+=[bind(D/'PLAN.md')]
        elif key in ('visual_gate','look','construction_interfaces','posed_interface528'):
            status=verdict['projected_support']
            desc=verdict['support_observation']
            if not records or records[-1]['kind']!='observations':
                if status=='PASS':status='NOT_RUN'
        checks.append(dict(id=key,kind=kind,status=status,observation=desc,evidence=e,action_taken=verdict['next']))
    report=dict(packet_digest=packet['packet_digest'],checks=checks,
        hypotheses=[dict(prediction='The guard will yield with the boots while keeping his turban and gold sash comparatively steady in the shot.',observation=verdict['support_observation'],response=verdict['next'],result='resolved' if verdict['projected_support']=='PASS' else 'open')],
        adjacent_regressions='Checked all ten guard traces, the full film at each exterior exposure, the source-frame map, and the original audio. The film camera was held fixed for all twenty revised frames.',
        stopping_reason=verdict['reason'])
    write('knowledge-review.json',report);gate=pk.check_review(Path.cwd(),packet,report);write('knowledge-gate.json',gate)
    g=controller.governance_status(task)
    write('investment-status.json',{k:g[k] for k in ('decision','remaining','blocked_features')})
    if g['decision']=='STOP_AND_REALLOCATE':
        write('handoff-record.json',controller.handoff438(task,'method_stop',dict(pass_review_summary=bind(D/'review-result.json'),scoped_proof=bind(D/'disposition.json'),full_gate=bind(D/'knowledge-gate.json')),'quiet-pose114-withheld-ensemble'))
    ledger=Ledger(Path('.runtime/experiment-ops.sqlite3'));experiment='sikh-crowd-finish-ab-20261125'
    known={e['event_id'] for e in ledger.events()}
    for step in ('source','step','load','plant','matched','whole_step'):
        run=read(D/(step+'-run.json'))
        directory=Path(run['artifacts']['snapshot']['path']).parent
        for typ,name in [('job_started','job.json'),('job_completed','worker-status.json')]:
            f=directory/name;eid=episode+'-'+step+'-'+typ
            if eid not in known:
                ledger.append(dict(event_id=eid,event_type=typ,utc=datetime.fromtimestamp(f.stat().st_mtime,timezone.utc).isoformat(),experiment_id=experiment,episode_id=episode,task_id=task,phase='render',job_id=run['id'],run_id=run['id'],evidence_ref=str(f),reason='Job file written or worker result saved. Controller admission overhead is outside this interval.'))
    for typ,suffix,attrs in [('work_ended','work_ended',dict(actor='assistant',activity_id='quiet-upper-body')),('close','close',dict(disposition='YELLOW',reason=verdict['reason']))]:
        eid=episode+'-'+suffix
        if not any(e['event_id']==eid for e in ledger.events()):
            ledger.append(dict(event_id=eid,event_type=typ,utc=datetime.now(timezone.utc).isoformat(),experiment_id=experiment,episode_id=episode,task_id=task,phase='review',evidence_ref=str(D/'review-result.json'),**attrs))
    rec=[e for e in ledger.events() if e['episode_id']==episode]
    write('operating-events.json',rec)
    write('operating-summary.json',ops.build_report(rec,experiment))
    print('Review registered as',review['independent_receipt'],'; full production gate',gate['ready_for_review'],flush=True)

if __name__=='__main__':
    with scope():main()
