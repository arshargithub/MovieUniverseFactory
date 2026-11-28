"""Preserve findings from the separate review; close this camera experiment."""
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
    task='sikh-crowd-continuous'; episode='two-bank-camera111'
    verdict=read(D/'disposition.json')
    assert (D/'REVIEW.md').is_file()
    raw=read(D/'independent/raw.json')['result']
    req=read(D/'independent/request.json')['request']
    with closing(controller.connect()) as con:ev=eyes.events(con)
    records=[e for e in ev if e['kind'] in ('observations','observation_withheld') and e['data'].get('request')==req]
    rows=eyes.cell_rows(raw)
    if records and records[-1]['kind']=='observations':
        if not any(e['kind']=='technical' and e['data'].get('request')==req for e in ev):
            eyes.technical(controller,req,[dict(status='PASS',evidence=bind(D/'edit-check.json'),observation='Twenty native pictures separately verified inside two edits, all exterior pictures and audio packets preserved.')],'two-bank111-technical')
        if not (D/'scoped-receipt.json').exists():
            write('scoped-receipt.json',eyes.seal(controller,req,'two-bank111-seal'))
    packet_record=next(e['data']['packet'] for e in ev if e['kind']=='request' and e['data']['request']==req)
    wider=raw['outcome_review517']
    statuses={k:v['status'] for k,v in rows.items()}
    from movie_factory.pass_review import blocking
    flags=set(statuses.values())|{wider['status']}
    failed='FAIL' in flags or any(blocking(row) for row in rows.values()) or any(r.get('severity')!='optional' for r in wider.get('unlisted_findings',[]))
    independent=dict(status='FAIL' if failed else ('PASS' if flags=={'PASS'} else 'PARTIAL'),verdicts=statuses,scope=packet_record['domain'],observation=wider['observation'],wider=wider,response=bind(D/'independent/raw.json'))
    review=dict(task=task,cycle=111,candidate=packet_record['candidate'],camera=verdict,independent=independent,
        internal=dict(status='PARTIAL',observation=verdict['support_observation'],report=bind(D/'REVIEW.md')),
        independent_critic_request=req,
        independent_receipt=records[-1]['kind'] if records else 'unregistered',
        independent_response=bind(D/'independent/raw.json'),builder=bind(D/'REVIEW.md'),
        edit=bind(D/'edit-check.json'),checks=bind(D/'all-camera-checks.json'),human_playback='PENDING',
        production_approved=False)
    write('review-result.json',review)
    packet=read(D/'trial-knowledge-packet.json')
    checks=[]
    for r in packet['obligations']:
        kind=r['check_kind'];key=r['id']
        status='NOT_RUN';desc='Outside the camera framing proof.';e=[bind(D/'review-result.json')]
        if kind=='technical':
            status='PASS';desc='All twenty new projections, registered ensemble pose values, both edited film clocks, preserved audio packets and every surrounding decoded picture were verified.';e+=[bind(D/'edit-check.json'),bind(D/'all-camera-checks.json')]
        elif kind=='process':
            status='PASS';desc='The reference, original and adjusted composition, source controls and the separate critic result are documented.';e+=[bind(D/'PLAN.md')]
        elif key in ('visual_gate','look','construction_interfaces','posed_interface528'):
            status=verdict['projected_support']
            desc=verdict['support_observation']
            if not records or records[-1]['kind']!='observations':
                if status=='PASS':status='NOT_RUN'
        checks.append(dict(id=key,kind=kind,status=status,observation=desc,evidence=e,action_taken=verdict['next']))
    report=dict(packet_digest=packet['packet_digest'],checks=checks,
        hypotheses=[dict(prediction='Horizontal framing will reveal the widening gap and the short receiving step.',observation=verdict['support_observation'],response=verdict['next'],result='resolved' if verdict['projected_support']=='PASS' else 'open')],
        adjacent_regressions='Checked all ten guard traces, the full film at each exterior exposure, the source-frame map, and the original audio. The change loses the torch at the far right of the old composition.',
        stopping_reason=verdict['reason'])
    write('knowledge-review.json',report);gate=pk.check_review(Path.cwd(),packet,report);write('knowledge-gate.json',gate)
    g=controller.governance_status(task)
    write('investment-status.json',{k:g[k] for k in ('decision','remaining','blocked_features')})
    if g['decision']=='STOP_AND_REALLOCATE':
        write('handoff-record.json',controller.handoff438(task,'method_stop',dict(pass_review_summary=bind(D/'review-result.json'),scoped_proof=bind(D/'disposition.json'),full_gate=bind(D/'knowledge-gate.json')),'two-bank111-withheld-ensemble'))
    ledger=Ledger(Path('.runtime/experiment-ops.sqlite3'));experiment='sikh-crowd-finish-ab-20261125'
    known={e['event_id'] for e in ledger.events()}
    for step in ('source','load','plant','matched'):
        run=read(D/(step+'-run.json'))
        directory=Path(run['artifacts']['snapshot']['path']).parent
        for typ,name in [('job_started','job.json'),('job_completed','worker-status.json')]:
            f=directory/name;eid=episode+'-'+step+'-'+typ
            if eid not in known:
                ledger.append(dict(event_id=eid,event_type=typ,utc=datetime.fromtimestamp(f.stat().st_mtime,timezone.utc).isoformat(),experiment_id=experiment,episode_id=episode,task_id=task,phase='render',job_id=run['id'],run_id=run['id'],evidence_ref=str(f),reason='Job file written or worker result saved. Controller admission overhead is outside this interval.'))
    for typ,suffix,attrs in [('work_ended','work_ended',dict(actor='assistant',activity_id='two-bank-camera-proof')),('close','close',dict(disposition='YELLOW',reason=verdict['reason']))]:
        eid=episode+'-'+suffix
        if not any(e['event_id']==eid for e in ledger.events()):
            ledger.append(dict(event_id=eid,event_type=typ,utc=datetime.now(timezone.utc).isoformat(),experiment_id=experiment,episode_id=episode,task_id=task,phase='review',evidence_ref=str(D/'review-result.json'),**attrs))
    rec=[e for e in ledger.events() if e['episode_id']==episode]
    write('operating-events.json',rec)
    write('operating-summary.json',ops.build_report(rec,experiment))
    print('Review registered as',review['independent_receipt'],'; full production gate',gate['ready_for_review'],flush=True)

if __name__=='__main__':
    with scope():main()
