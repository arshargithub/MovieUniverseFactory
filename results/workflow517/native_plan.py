"""Authored infrastructure proof through the existing serial controller.

Not an artistic correction or a reset of the leader task. No legacy launcher.
Planning and challenge are separate invocations so the actual challenge is read.
"""
import json
from pathlib import Path
from movie_factory import production_workflow as w, production_knowledge as p
from movie_factory import planning_pipeline as pp, expert_planning as ep
from movie_factory import production_governance as g

R=Path(__file__).resolve().parents[2]; D=R/'results/workflow517/native'; D.mkdir(exist_ok=True)
C=w.Controller(R,'.runtime/factory-entry.sqlite3'); T='workflow517-native-evidence'
SOURCE='.runtime/factory-native/grip508-c556-gripTarget/scene.blend'
AUTH='results/workflow517/DIRECTOR517.md'
FAMILY='workflow517-evidence-family'; CAP='workflow517-evidence-capability'

def bind(path):return dict(path=path,sha256=p.file_hash(R/path))
def save(name,value):
    path=D/name
    path.write_text(json.dumps(value,indent=2)+'\n')
    return bind(str(path.relative_to(R)))

def prepare():
    # New reviewed infrastructure task: same preserved accepted asset, no art.
    task=p.read_json(R,'results/workflow517/knowledge-task.json')
    task.update(id=T,canonical_task='sikh335-supporting-appearance',operation='render',entities=['knowledge'],
        intent='Qualify fixed visible-owner readbacks and restored transient perturbation; no artistic successor.')
    paths=dict(direction=AUTH,learnings='results/review509-reference-audit/REPORT.md',
        film_language='docs/knowledge/CURRENT_PRODUCTION_STATE.md',
        director_preferences='results/workflow517/STRATEGY.md',
        references='results/workflow517/CAPABILITY_ENVELOPE.json',
        controls='results/workflow517/native/knowledge-task.json',
        constraints='docs/knowledge/OUTPUT_REVIEW_485.md')
    extra=[SOURCE,'src/movie_factory/adapters/blender/evidence517.py',
        'src/movie_factory/adapters/blender/nihang_control.py','src/movie_factory/native_admission.py',
        'results/workflow517/native_plan.py','tests/test_qualification517.py']
    task['inputs'].update({path:p.file_hash(R/path) for path in list(paths.values())+extra
                          if path!=paths['controls']})
    save('knowledge-task.json',task); k=p.task_packet(R,task); save('knowledge-packet.json',k)
    assert k['dispatch_ready'],k['blockers']
    ids=['preservation','ownership','coupling']
    targets=dict(preservation='Accepted source bytes stay unchanged; disposable save/reopen preserves evaluated baseline.',
        ownership='Read actual visible fist, wrist bridge, body, shaft and arm bones at frame276 in declared512px EEVEE view.',
        coupling='Transient upper-arm perturbation exports changed and unchanged owners, then restores evaluated baseline; no moving grip claim.')
    reqs=[dict(id=i,criterion=targets[i],modes=['technical'],director_av=False) for i in ids]
    ref=dict(id='accepted_source',role='directional_design',binding=bind(SOURCE),
        authority='Director509 accepted static fist/wrist only;517 authorizes infrastructure qualification.',
        scope='Exact static frame276 owner and source-state control.',fidelity='No saved actor pose or mesh edits.',
        allowed_variation='Diagnostic camera/renderer settings and transient restored2degree bone probe only.',
        not_authority='No moving contact, anatomical judgment, upper-arm acceptance or artistic qualification.',
        aspects=[dict(id='owner_state',instruction='Compare actual evaluated state and retain accepted static-only restriction.',requirements=ids)])
    need=dict(id='native_owner',purpose='technical_validation',question='Which actual visible objects follow the declared arm controls?',
              critical=True,coverage=['baseline','perturbed','restored'])
    ready=dict(version=1,scope=dict(version=1,id=T,kind='production',needs=[need]),decisions=dict(native_owner=dict(
        decision='reuse_existing',status='sufficient',reason='The native source, not inferred finger bones, governs ownership.',
        reopen_when='Owner, frame, rig, handler or camera changes.',references=[dict(id=ref['id'],origin='accepted_asset',
            observation='Source has a frame276 source-only fist marker; read visible donor separately from underlying body.',
            governs='Exact geometry/state identity, not future animation.',excluded_authority=ref['not_authority'],
            provenance=SOURCE,rights_use='reference_only',coverage={s:'Actual evaluated source controls.' for s in need['coverage']},
            evidence=[ref['binding']])])) )
    notes=dict(direction='517 adopts516items1–8; do not execute9 or renew artistic correction limits.',
        learnings='Static accepted enclosure does not prove moving ownership; technical validity is not visual acceptance.',
        film_language='Accepted Pashtun and rearing/tail/camera remain protected; no style comparison is claimed by this technical probe.',
        director_preferences='One small causal proof, not another broad anatomy campaign; keep failures and unknowns visible.',
        references='Use exact276source as state truth, not moving contact or upper-arm form authority.',
        controls='Apply fresh pilot obligations; preserve original556/max561history and all stops.',
        constraints='Canonical router/Bridge and frozen post-execution evidence; no raw native commands or unqualified artistic promotion.')
    sources=[dict(id=cat,category=cat,binding=bind(path),status='adopted',required=True,
        statement=notes[cat],scope='517 technical proof only',lines=[1,min(24,len((R/path).read_text().splitlines()))])
        for cat,path in paths.items()]
    refs=[ref]; intent='Qualify actual native evidence ownership and transient-control restoration without authoring an artistic successor.'
    protected=['Original556native bytes','Director509static-only acceptance and deferrals','Accepted horse/rear/tail/camera','All original artistic task counters/stops']
    lenses={'production_reuse':ids,'camera_editorial':['ownership'],'animation_physics':['coupling'],'anatomy_contact':['ownership','coupling']}
    reasons=dict(production_reuse='Preserve source and evidence provenance through admitted save and fresh reopen.',
        camera_editorial='Bind real renderer/frame/view and ray-visible subject, not a crop label.',
        animation_physics='Test actual evaluated coupling under a small reversible perturbation; not fluidity.',
        anatomy_contact='Read visible surface owner separately from underlying arm bones; do not judge anatomy.',
        story_performance='No audience performance is changed or qualified.',effects_environment='No environment/FX edits or simulation claim.',
        sound_music='No audio output or review.')
    beats=[dict(id='producer',audience_read='Infrastructure evidence only; no production-media readiness claim.',
        framing='Exact static276 diagnostic palmar512square EEVEE; actual camera/readback exported.',
        lenses={name:dict(applies=name in lenses,why=reasons[name],requirements=lenses.get(name,[])) for name in ep.LENSES})]
    realizations={i:dict(beats=['producer'],lenses=[n for n,v in lenses.items() if i in v],
        derivation=targets[i],origin='craft_inference',priority='quality_floor',reference_ids=[ref['id']],
        method='Admitted save followed by fresh-process fixed readback/render; transient pose is restored before render.',
        interfaces=['Native source → evaluated visible mesh','Rig controls → body/hand/shaft','Camera → projection/first-hit owners'],
        early_proof='Baseline owner map and source hash before any artistic use.',
        failure_condition='Missing/wrong owner, changed source, unreported perturbation, restoration drift or wrong engine/frame.',
        reopen_when='Source, handler, view, requested pose or owner binding changes.') for i in ids}
    applications=dict(reuse_envelope='Reuse actual saved556state; no character rebuilding.',authority=notes['direction'],strategy=intent,
        visual_gate='Actual PNG is technical progress only; no hand anatomical pass.',anticipation='Wrong subject, stale bones and hidden coupling are explicit failure hypotheses.',
        stopping='One infrastructure trial, zero artistic corrections; failures return evidence, not a renamed grip campaign.',
        versioning='Bind native/handler/recipes and preserve before/after state.',economics='One local worker; capture elapsed jobs, no invented savings.',
        retrieval='Fresh source excerpts and pilot obligations; absence of pilot coverage is not irrelevance.',current_state=notes['controls'],
        au_reuse='Selected-owner proof is not whole-project backup or portable asset qualification.',au_review=notes['learnings'],
        look='No look changes or style acceptance; accepted co-star baseline remains frozen.',
        render_profile='Fixed512EEVEE diagnostic is not Metal finishing or pixel-repeat qualification.',
        cache_safety='One worker, source immutable, no embedded scripts/credentials/preferences or cache mutation.',
        au_surface='Materials and lighting are preserved; no surface quality claim from diagnostic ownership pixels.')
    mapping={o['id']:dict(requirements=ids,reason=applications[o['id']]) for o in k['obligations']}
    save_recipe=save('save-recipe.json',dict(operation='nihang_save',frame=276,width=512,height=512,samples=4))
    probe_recipe=save('probe-recipe.json',dict(operation='nihang_evidence517',frame=276,frames=[276],view='grip508_palmar',width=512,height=512,samples=4))
    steps=[dict(id='save',kind='proof',depends_on=[],requirements=['preservation'],native_recipe=save_recipe,
                acceptance='Parent unchanged; actual native derivative and state inventory returned.'),
           dict(id='probe',kind='proof',depends_on=['save'],requirements=ids,native_recipe=probe_recipe,
                acceptance='Actual owner/bone readbacks, restored control, exact view/renderer and decoded PNG; no artistic acceptance.')]
    bound={path:bind(path) for path in set(paths.values())|set(extra)}
    bound.update({b['path']:b for b in [save_recipe,probe_recipe]})
    b=dict(schema=1,route='production',intent=intent,audience_result='No unqualified evidence is promoted into a production correction.',
        strategy='Fixed owner export, one transient causal perturbation and independent fresh-process baseline.',
        early_proof='Preserved-source save/readback before any new art.',scope='517 infrastructure readback only.',
        exclusions='No saved artistic edits, motion performance, paid calls, cloud or accepted asset changes.',
        open_decisions=[],offline_only=False,protected=protected,source_bindings=bound,
        knowledge_task=paths['controls'],knowledge_digest=k['packet_digest'],knowledge_mapping=mapping,requirements=reqs,
        capabilities={m:m not in {'direct_audio','direct_motion'} for m in w.rc.MODES},references=refs,
        reference_readiness=ready,reference_mapping={i:['native_owner'] for i in ids},
        reference_plan={ref['id']:dict(reference_digest=p.digest(ref),application=ref['fidelity'])},
        expert_plan=dict(version=1,beat_intents={'producer':intent},beats=beats,realizations=realizations))
    b['expert_plan']['challenge']=dict(plan_digest=ep.plan_digest(b),open_issues=[],
        intent_coverage={'producer':dict(requirements=ids,reason='Technical evidence ownership and source preservation only.')},
        cross_discipline_conflicts='Actual2degree evaluated change may reveal static unbound hand; this is a limitation, not a producer failure to conceal.',
        omission_probe='Check parent hash, actual visible donor, underlying body, shaft, bridge and bones; projection alone does not prove visibility.',
        scope_tradeoff='Static276source restriction prevents moving proof; no art successor or motion qualification.')
    b['production_contract397']=dict(version=1,family=FAMILY,capability=CAP,
        criteria=[dict(id=i,kind='evidence',critical=True,anchor=targets[i],assessor='agent technical source comparison',
            coordinate_space='Actual evaluated world coordinates and image projection',profile='276 EEVEE512square',
            invalidation='Changed source/handler/pose/view',references=[ref['id']],cells=['276'],human_av=False,
            threshold=None,comparator=None) for i in ids],feature_map={i:['owner_readback'] for i in ids},
        input_proofs=[],operations=[dict(id=s['id'],recipe=s['native_recipe'],requires=[] if s['id']=='save' else ['transport'],
            produces=['transport'],prerequisite_steps=s['depends_on'],**{'class':'control'}) for s in steps],
        scope=dict(question=intent,decision='keep',first_operation='save',success_next='Use verified producer only within documented static scope.',
            failure_next='Keep evidence NOT_RUN and repair producer, never artistic mesh.',smaller_proof='Fixed276baseline before any animation.',
            coupling_counterexample='Rig bone can move while visible static donor does not.',discriminator='Export both real visible donor and evaluated body under one restored perturbation.',
            prerequisites=[],changes=[dict(domain='technical export',control='fixed transient upper-arm2degree')],
            invariants=[dict(owner='director',condition='All accepted art and original counters unchanged.')],evidence={'authority':bind(AUTH)}))
    b['quality511']=dict(version=1,source=bind(AUTH),regions=[dict(id=i,mode='frozen',entities=[owner],selectors={owner:[owner]},criteria=ids)
        for i,owner in [('hand','502 UNBOUND static fist target'),('body','MF coherent Nihang body'),('bridge','504 static wrist bridge input'),('shaft','leader spear shaft')]],
        dependencies=[['hand','body'],['hand','bridge'],['hand','shaft']],evidence_conditions={'ownership':{'276':[dict(
            subject='502 UNBOUND static fist target',engine='BLENDER_EEVEE_NEXT',frame=276,view='grip508_palmar',width=512,height=512)]}})
    principles=p.read_json(R,'results/workflow517/principles.json')['principles']
    b['learning_transfer517']=dict(version=1,semantic_status='REQUIRES_ACTUAL_CHALLENGE',principles=principles,
        derivations=[dict(id=i,origin='learning',principles=['evidence_owner','coupled_chain'],applicability='Visible static donor and underlying arm rig are different owners.',
            mechanism=targets[i],observable_target=targets[i],failure_probe=realizations[i]['failure_condition'],
            limits='Not anatomical or moving contact qualification.',influence_regions=['hand','body','bridge','shaft'],reference_needs=['native_owner']) for i in ids])
    w.validate_brief(R,b,'production','local_native');save('brief.json',b);save('steps.json',steps)
    direction=dict(intent=intent,deliverable_id=T,references=refs,protected=protected,beat_intents={'producer':intent},
        knowledge_task=b['knowledge_task'],knowledge_digest=k['packet_digest'],context_sources=sources,reference_scope=ready['scope'])
    C.route_request('workflow517-native-entry',dict(text=intent,operations=['native_inspect','render'],authority=bind(AUTH),
        rationale='Bounded infrastructure qualification under adopted item5; no artist correction or renamed leader task.'))
    C.create(T,'production',bind(AUTH),'workflow517-native-create',max_corrections=1,direction=direction,mode='local_native',admission='workflow517-native-entry')
    # A single technical cycle. Existing leader capability/counters remain unchanged.
    parent=None
    for kind,ident in [('release','workflow517-evidence-release'),('milestone','workflow517-evidence-milestone'),('capability',CAP),('family',FAMILY)]:
        C.governance(T,'node',dict(id=ident,kind=kind,parent=parent,limit=1,authority=bind(AUTH),
            purpose='One source-preserving infrastructure proof, not artistic anatomy work.'),'workflow517-'+kind)
        parent=ident
    s=C.state(T)
    C.governance(T,'migrate',dict(task=T,state_digest=p.digest(s),baseline_slots=0,original_limit=1,
        features=['owner_readback'],historical_age={'owner_readback':0},history_evidence={'scope':bind(AUTH)},
        unknowns=['Actual producer result not run.'],profile=g.DEFAULTS,node=FAMILY,remaining_allocation=1,authority=bind(AUTH),lane='engineering'),'workflow517-migrate')
    artifacts=dict(GROUNDING=dict(uses={i:dict(disposition='apply',reason=notes[i],implication=notes[i]) for i in paths},
        knowledge_uses={i:v['reason'] for i,v in mapping.items()},reconciliation='517new engineering scope preserves original stopped art task; no implied moving acceptance.',
        unresolved=[],reference_readiness=ready),DERIVING=dict(requirements=reqs,beats=beats,
        derivations={i:{key:v[key] for key in pp.DERIVATION_FIELDS} for i,v in realizations.items()},
        context_mapping={i:dict(requirements=ids,reason=notes[i]) for i in paths},knowledge_mapping=mapping,
        reference_readiness=ready,reference_mapping=b['reference_mapping']),STRATEGIZING=dict(brief=b,
        method_choice=dict(chosen=b['strategy'],alternatives='Mock-only cannot establish producer behavior; raw native launch violates admission.',
            evidence_status='hypothesis',discriminating_test=b['production_contract397']['scope']['discriminator']),
        steps=steps,resource_scope='One technical cycle, two serial local jobs, no art corrections, model calls or spending.',
        replan_triggers='Stop at source mutation, unknown owner or restoration drift; do not patch anatomy.'))
    for stage in pp.STEPS[:3]:
        packet=C.packet(T);result=dict(input_digest=packet['planning_input_digest'],outcome='complete',artifact=artifacts[stage])
        C.submit(T,packet['actor'],packet['ticket'],result,'workflow517-native-'+stage);save(stage.lower()+'.json',result)
    packet=C.packet(T);packet.pop('ticket',None);save('challenge-input.json',packet)
    print('Prepared through STRATEGIZING; fresh challenge required.')

if __name__=='__main__':prepare()
