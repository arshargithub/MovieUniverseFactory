"""Close scoped455 records without native work or remote operations."""
import json
from datetime import datetime, timezone
from pathlib import Path

from movie_factory.experiment_ledger import Ledger, episode_report
from movie_factory.production_knowledge import file_hash

R = Path.cwd()
D = R / 'results/nihang455-spear-arm'
now = datetime.now(timezone.utc).isoformat()
L = Ledger(R / '.runtime/experiment-ops.sqlite3')
events = L.events()
ids = {e['event_id'] for e in events}
for kind, extra in [('work_ended', {'activity_id': 'native455-work'}),
                    ('close', {'disposition': 'YELLOW'})]:
    eid = 'native455-' + kind
    if eid not in ids:
        L.append(dict(event_id=eid, experiment_id='SERIES01-NIHANG',
                      episode_id='native455', task_id='sikh335-supporting-appearance',
                      utc=now, event_type=kind, phase='closure',
                      reason='Scoped arm/source/image evidence complete; Director313 AV review pending. No global leader acceptance.',
                      evidence_ref='results/nihang455-spear-arm/HANDOFF.json', **extra))
episode = [e for e in L.events() if e['episode_id'] == 'native455']
report = episode_report(sorted(episode, key=lambda e: e['utc']))
report['limitations455'] = 'Initial planning capture gap; exact total net effort/tokens unknown. Actual job leases include validation/transport, not pure rendering or CPU utilization. No Director idle inferred.'
(D / 'ACCOUNTING.json').write_text(json.dumps(dict(events=episode, report=report), indent=2) + '\n')

p = R / 'docs/planning/RELEASE_01_STATUS.json'
s = json.loads(p.read_text())
s['substantive_exchange_count'] = max(455, s['substantive_exchange_count'])
s['updated_date'] = now[:10]
s['current_next_action'] = (
    '455: supported near90degree raised spear arm and current hand corrections incorporated in full140frame rearing preview. '
    'Exact actor/horse/pole guards, refreshed current-input flag, scoped frame/source review retained; Director313 fullspeed AV pending. '
    '375→385 grant completed; no386 authority inferred. Next proposed unit: rugged leader face/attention at accepted425 camera, '
    'preserving arm/hands/horse/rear/tail/flag/camera/audio. Fresh finite authority and task reconciliation before native edits. '
    'See results/nihang455-spear-arm/README.md and HANDOFF.json. Checkpoint460; AWS/S3 parked.'
)
s['next'] = s['current_next_action']
s['native455'] = dict(
    handoff={'path': 'results/nihang455-spear-arm/HANDOFF.json', 'sha256': file_hash(D / 'HANDOFF.json')},
    native={'path': '.runtime/factory-native/leader455-c381-arm-flag455/scene.blend',
            'sha256': 'e4fe22fe7eafb28cb78200dab5806eda899905a84b3d67c9493614e03516ca78'},
    preview='results/nihang455-spear-arm/final/rearing-current-hands-arm455.mp4',
    status='SCOPED_SOURCE_IMAGE_PASS_DIRECTOR_AV_PENDING',
    authority='Existing task and history retained; numbered385ceiling reached; no automatic next grant.',
    remaining='Whole leader face/clothing/saddle, crowd/principalSikh and complete sequence remain unfinished.',
    next_checkpoint=460)
p.write_text(json.dumps(s, indent=2) + '\n')

p = R / 'docs/engineering-intelligence/events.json'
e = json.loads(p.read_text())
eid = 'native455-supported-arm-outcome-20261101'
if not any(x['event_id'] == eid for x in e['events']):
    e['events'].append(dict(
        event_id=eid, event_type='engineering_outcome', recorded_date=now[:10],
        reported_model=None, reported_reasoning_effort=None, runtime_verified=False,
        policy_default='Sol6.1High under359/360; no escalation or separate runtime call.',
        scope='Supported raised spear arm; constant grip station, local hand and accepted horse/action preservation; current-pole flag refresh; full source-bound preview.',
        failure_class=['curve_query_type', 'stale_cloth_input', 'cross_cycle_render_parent',
                       'post_return_parent_lookup', 'historical_trial_closure', 'eevee_repeat_noise',
                       'audio_packet_shortest_video_truncation'],
        outcome='Scoped343static and140pose/source/image review retained; full140frame H264/AAC preview. Both current local hand corrections incorporated. Flag rebaked against current pole under existing solver guards. StrictRGB0 failures preserved and transport-only repeat proxy calibrated to1LSB/64pixels; no artistic threshold lowered. DirectorAV and wholeleader approval pending.',
        evidence=['results/nihang455-spear-arm/HANDOFF.json',
                  'results/nihang455-spear-arm/FORWARD_LEARNINGS.md',
                  'results/nihang455-spear-arm/RENDER_REPEAT_CALIBRATION385.md',
                  'results/nihang455-spear-arm/ACCOUNTING.json'],
        implementation_commits=['4bcfacaa', '5b52f133'],
        engineering_subscription_usage=None, engineering_cost_usd=None,
        exact_net_work_seconds=None, experiment_provider_calls=0))
    p.write_text(json.dumps(e, indent=2) + '\n')
print('455 scoped records closed; DirectorAV pending; no native/remote operations.')
