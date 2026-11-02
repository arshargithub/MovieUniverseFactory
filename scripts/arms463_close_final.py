"""Validate inspected integration and queue human AV; never invent a verdict."""
import json
from pathlib import Path
from movie_factory import (production_workflow as wf, production_knowledge as pk,
    production_contracts as pc, production_governance as gov, retrospective as rt)
from movie_factory.native_admission import Bridge, validate_candidate
from movie_factory.review_metadata456 import validate_queue

R=Path.cwd();D=R/'results/workflow463-outcome-review';H=R/'results/workflow464-profile-continuation';O=D/'final'
T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3')
s=C.state(T);B=Bridge(C);runs=B.runs(s)
assert s['brief']['work_unit']['id']=='finish463' and s['cycle']<=405
bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p))
read=lambda p:json.loads(p.read_text())
review=read(D/'FRAME_REVIEW463.json')
assert review['status']=='PASS_SCOPED_TIMED_IMAGES'
assert review['inspected_frames']==list(range(276,368))
assert not review['open_visible_defects']
for p in review['evidence']:assert pk.file_hash(R/p['path'])==p['sha256']
encoding=read(O/'encoding463.json');index=read(O/'native-frame-index463.json')
assert len(index['frames'])==92 and index['fps']==24
assert [x['frame'] for x in index['frames']]==list(range(276,368))
assert all(x['max_rgb']<=1 and x['different_pixels']<=64 and x['camera_delta']==0
           for x in read(O/'duplicate-controls463.json'))
numbered=O/'rearing-current-arms463-numbered.mp4'
meta=numbered.with_suffix('.metadata.json');metadata=read(meta)
assert metadata['visual_label_check']=='PASS' and metadata['frame_count']==92
assert metadata['source']==encoding['candidate']
assert pk.file_hash(numbered)==metadata['candidate']['sha256']
for run in runs.values():B.qualified(run)
integrated=read(D/'OUTCOME_INTEGRATED463.json')
assert integrated['status']=='PASS_SCOPED_IMAGES'
assert integrated['clip']==bind(numbered)
assert integrated['manifest']==s['brief']['outcome_review463']['manifest']
validate_candidate(C,s,integrated)
pc.review(R,s['brief'],integrated['candidate'],integrated,
          subset=['preservation','leader','ownership455','flag455'])
source=index['source'];assert source==runs['source463']['artifacts']['native']
queue=dict(status='AWAITING_DIRECTOR_AV',owner='director',
    scope='Both-arm reference-led command276..367, current-input flag, accepted horse/tail/camera and existing music. Broader leader appearance and crowd are unfinished.',
    candidate=dict(clip=bind(numbered),native=source,manifest=bind(O/'native-frame-index463.json')),
    review_metadata=[bind(meta)],outcome_review463=bind(D/'OUTCOME_INTEGRATED463.json'),
    requirements=[dict(id=q['id'],criterion=q['criterion'],director_av=q['director_av']) for q in s['brief']['requirements']],
    protected=dict(horse=bind(R/'.runtime/factory-native/sikh373-motion-c80-contact/scene.blend'),
        pashtun=bind(R/'.runtime/art-direction/series01-finish248/delivery01/pashtun-20s.mp4'),
        audio=encoding['audio_source'],tail='Approved430; unchanged horse signature.',
        camera='Accepted425; source/profile/repeat controls bound in PROFILE_MATCH463.json.'),
    agent_checks=review['agent_checks'],
    pending_human_judgments=[
        'Does the raised preparation, downstroke and ground tap feel purposeful at normal speed?',
        'Do both arms, wrists and rein/shaft contacts look natural through the whole rear?',
        'Does the command/flag performance work with the accepted horse action and existing music?'],
    open_visible_defects=[],outside_scope_known_unresolved=[
        'Broader leader face/attention, chola, underarm/wardrobe and saddle finish',
        'Crowd, principal Sikh completion and whole-trailer integration'],
    technical_limits=['432x768four-sample review preview, not release master.',
        'Timed image/source checks are not direct audiovisual judgment; listening NOT_RUN.',
        'Known-history same-agent calibration is not an independent vision qualification.',
        'Legacy307capsule remains preserved, not repinned.'],
    production_approved=False,correction_ceiling=s['max_corrections'])
validate_queue(R,queue)
(D/'AV_QUEUE.json').write_text(json.dumps(queue,indent=2)+'\n')
packet=pk.task_packet(R,pk.read_json(R,s['brief']['knowledge_task']))
application=read(D/'KNOWLEDGE_APPLICATION463.json')
assert set(application)=={o['id'] for o in packet['obligations']}
evidence=[bind(D/p) for p in ['KNOWLEDGE_APPLICATION463.json','FRAME_REVIEW463.json',
    'OUTCOME_INTEGRATED463.json','PROFILE_MATCH463.json','AV_QUEUE.json']]+[bind(H/'CALIBRATION_FINAL_464.md')]
checks=[dict(id=o['id'],kind=o['check_kind'],status='PASS',
    action_taken=application[o['id']],observation='Explicit scoped application/disposition; fullspeed Director AV remains pending.',
    evidence=evidence) for o in packet['obligations']]
k=dict(packet_digest=packet['packet_digest'],checks=checks,
    hypotheses=review['hypotheses'],adjacent_regressions=review['adjacent_regressions'],
    stopping_reason='Current integrated arm correction ready for the fixed Director AV review; no broader production acceptance.')
(D/'knowledge-packet.json').write_text(json.dumps(packet,indent=2)+'\n')
(D/'knowledge-review.json').write_text(json.dumps(k,indent=2)+'\n')
gate=pk.check_review(R,packet,k)
(D/'knowledge-gate.json').write_text(json.dumps(gate,indent=2)+'\n')
assert gate['ready_for_review'],gate
with C.connect() as con:retro=rt.snapshot(con,T)
note='Current463arm/flag integrated image/source/technical scope complete; Director fullspeed AV pending. No whole-leader, crowd or release pass.'
lookup={c['id']:c['status'] for c in integrated['contract_checks397']}
obs=[dict(requirement=q['id'],status=lookup.get(q['id'],'NOT_TESTED'),observation=note)
     for q in s['brief']['requirements']]
for key in ['__worker__','bridge','reuse','__allowance__']:
    obs.append(dict(requirement=key,status='PASS',observation=note))
covered={x['requirement'] for x in obs}
for intervention in retro['interventions'].values():
    if intervention['plan']==pk.digest(s['brief']) and 'result' not in intervention and intervention['key'] not in covered:
        obs.append(dict(requirement=intervention['key'],status='NOT_TESTED',observation=note))
        covered.add(intervention['key'])
eid=f'arms463-c{s["cycle"]}-integrated-outcome'
ev=dict(frames=bind(D/'FRAME_REVIEW463.json'),queue=bind(D/'AV_QUEUE.json'),knowledge=bind(D/'knowledge-gate.json'))
batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt=eid,observations=obs,evidence=ev))]
lookup={x['requirement']:x['status'] for x in obs}
for ident,intervention in retro['interventions'].items():
    if intervention['plan']==pk.digest(s['brief']) and 'result' not in intervention:
        batch.append(dict(id=eid+'-'+intervention['key'],action='evaluate',data=dict(
            key=intervention['key'],evaluation=dict(admission_event=ident,outcome_event=eid,
                result='effective' if lookup.get(intervention['key'])=='PASS' else 'inconclusive',
                observation=note,evidence=ev))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'PASS',eid+'-complete')
receipt=C.handoff438(T,'director_review',dict(queue=bind(D/'AV_QUEUE.json'),
    report=bind(H/'README.md'),knowledge=bind(D/'knowledge-gate.json'),
    frame_review=bind(D/'FRAME_REVIEW463.json')),eid+'-handoff')
(D/'HANDOFF.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('Current463clip queued for Director AV. No production approval inferred.')
