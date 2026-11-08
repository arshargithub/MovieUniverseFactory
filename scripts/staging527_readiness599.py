"""Reconcile the actual evidence-only micro-motion scope, not a readiness waiver."""
import copy
import json
from movie_factory import production_knowledge as pk, production_contracts as pc


def apply(root, brief, save):
    bind = lambda q: dict(path=q, sha256=pk.file_hash(root/q))
    ready = brief['reference_readiness']
    ready['scope']['kind'] = 'micro_motion'
    command = next(n for n in ready['scope']['needs'] if n['id']=='command')
    command['question'] = 'Which mounted support and phase relationships must this initial side-drop retain? Hoist is a deferred parent dependency.'
    support = next(n for n in ready['scope']['needs'] if n['id']=='arm_support455')
    support['question'] = 'How do the upper arm, changing elbow, wrist and closed grasp support carry and lowering? No fixed bent-elbow rule.'
    need = dict(id='drop_clock527', purpose='motion_mechanics', critical=True,
                question='Does deliberate lowering start and reach ground at the reference-relative elapsed times, without global retiming?',
                coverage=['onset','plant'])
    ready['scope']['needs'].append(need)
    selected = copy.deepcopy(ready['decisions']['command']['references'])
    selected = [r for r in selected if r['id']=='mounted_performance429']
    assert len(selected)==1
    selected[0].update(coverage=dict(onset='Reference438 origin;444 release begins lowering.',plant='Reference462 first planted frame;465 still low.'),
                       observation='Original30fps source, mirrored for analysis only: deliberate release then grounded plant. Frames have sampling/projection uncertainty.',
                       governs='Phase-relative clocks only; image pose/path and full-speed naturalness are separate checks.')
    ready['decisions'][need['id']] = dict(decision='reuse_existing',status='sufficient',references=selected,
        reason='Director supplied real motion video governs this action, not static grip photos.',
        reopen_when='Phase landmarks or source clocks prove ambiguous; no exact3Dangle inference.')
    criterion = copy.deepcopy(next(c for c in brief['production_contract397']['criteria'] if c['id']=='ownership455'))
    criterion.update(id='drop_clock527',kind='measurement',cells=['onset','plant'],
        anchor='Original video relative release/plant clocks, independently from contact, anatomy and biological fluidity.',
        metric_key='absolute_phase_error_seconds',comparator='lte',threshold=.1,
        coordinate_space='elapsed_seconds',profile='Reference438origin30fps; candidate276origin24fps; onset444/281 and plant462/296. Sampling uncertainty <=1frame per source.',
        assessor='Source-frame/clock arithmetic; not an artistic speed or naturalness verdict.',
        references=['leader_reference429'])
    # Real positive/current and late-contact negative controls. This calibrates
    # clock arithmetic only, not visual anatomy or natural performance.
    for name,cycle,frame in [('calibration',598,296),('negative_control',595,300)]:
        folder=f'.runtime/factory-native/staging527-c{cycle}-stageBody'
        report=pk.read_json(root,folder+'/pose527.json')
        contacts=[r['frame'] for r in report['rows'] if r['ground_clearance_m']<=.0031]
        assert min(contacts)==frame
        candidate=dict(version=f'staging527-{cycle}-clock-control',artifacts=dict(native=bind(folder+'/scene.blend'),readback=bind(folder+'/pose527.json')))
        raw=dict(cell='plant',candidate_digest=pk.digest(candidate),coordinate_space=criterion['coordinate_space'],profile=criterion['profile'],
                 reference_frame=462,reference_origin=438,reference_fps=30,candidate_frame=frame,candidate_origin=276,candidate_fps=24,
                 absolute_phase_error_seconds=abs((frame-276)/24-(462-438)/30))
        measurement=save(f'clock599-{name}-raw.json',raw)
        criterion[name]=save(f'clock599-{name}.json',dict(schema=1,purpose=name,conditions=pc.metric_conditions(criterion),
            applicability='Clock-only tolerance0.1s exceeds one-frame uncertainty from each source (0.075s); rejects actual595late contact0.2s. No universal performance threshold.',
            control=dict(candidate=candidate,cell='plant',measurement=measurement)))
    brief['production_contract397']['criteria'].append(criterion)
    brief['production_contract397']['feature_map']['drop_clock527']=['leader-grasp-anatomy']
    brief['requirements'].append(dict(id='drop_clock527',criterion=criterion['anchor'],director_av=False,modes=['technical']))
    row=copy.deepcopy(brief['expert_plan']['realizations']['leader'])
    row.update(reference_ids=list(set(row['reference_ids']+['leader_reference429'])),
               lenses=['animation_physics','camera_editorial'],
               derivation='Reference video phase clocks are required for motion, separately from still-pose and grip-form controls.')
    brief['expert_plan']['realizations']['drop_clock527']=row
    brief['reference_mapping']['drop_clock527']=['drop_clock527']
    brief['reference_mapping']['leader'].append('drop_clock527')
    derivation=copy.deepcopy(next(x for x in brief['learning_transfer517']['derivations'] if x['id']=='leader'))
    derivation.update(id='drop_clock527',origin='craft_inference',reference_needs=['drop_clock527'],
        applicability='Phase timing from an actual motion reference, not static anatomy.',
        mechanism='Separate source frame origins and rates; compare release and contact landmarks independently.',
        observable_target='Onset and plant remain within the declared0.1s sampling-aware clock bound.',
        failure_probe='Actual595late contact fails; a good still pose cannot override a late phase.',
        limits='Clock calibration is not a biological fluidity or visual anatomical oracle.')
    brief['learning_transfer517']['derivations'].append(derivation)
    for beat in brief['expert_plan']['beats']:
        for lens in ['animation_physics','camera_editorial']:
            beat['lenses'][lens]['requirements'].append('drop_clock527')
    for key,row in brief['knowledge_mapping'].items():
        if key in {'au_performance','au_reference','anticipation'}:row['requirements'].append('drop_clock527')
    brief['quality511']['motion_timing']={'drop_clock527':{p:dict(criterion='drop_clock527',cell=p) for p in need['coverage']}}
    conditions=brief['quality511']['evidence_conditions']['leader']
    def profiles(frames,views,subject):
        return [dict(engine='BLENDER_EEVEE',frame=f,width=640,height=640,subject=subject,view=v) for f in frames for v in views]
    for key in list(conditions):
        conditions[key]=profiles([276,296,301],['connection519_stage_reference','connection519_stage_reverse'],'MF coherent Nihang body')
    for target in brief['reference_staging527']['motion_phases']['targets']:
        conditions[target['cell']]=profiles(target['candidate_frames'],['connection519_stage_reference','connection519_stage_reverse'],'MF coherent Nihang body')
    # Retain the accepted form's existing revealing coverage, not a weaker list.
    brief['requirements'][1]['criterion']=next(c['anchor'] for c in brief['production_contract397']['criteria'] if c['id']=='leader')
    return brief
