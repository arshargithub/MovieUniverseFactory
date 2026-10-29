"""Admit a frozen-media edit; never author native assets or reset horse grants."""
from pathlib import Path
import json
from movie_factory import production_knowledge as pk, production_workflow as wf
from movie_factory import planning_pipeline as pp, expert_planning as ep

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'results/horse422'
TASK = 'sikh422-frozen-context-edit'
def bind(path):
    p = ROOT / path
    return dict(path=str(path), sha256=pk.file_hash(p))
def save(name, value):
    (OUT / (name + '.json')).write_text(json.dumps(value, indent=2) + '\n')

packet = json.loads((OUT/'knowledge-packet.json').read_text())
assert packet['dispatch_ready'], packet['blockers']
authority = bind('results/horse422/REQUEST.md')
sources = []
specs = [
 ('direction','results/horse422/REQUEST.md','Requested two context cuts, accepted rear and tail next.'),
 ('learnings','results/horse421/SHOT_USE_ASSESSMENT.md','Shot-specific horse use; no universal anatomy claim.'),
 ('film_language','results/horse422/EDIT_STRATEGY.md','Preserve larger-than-life action/music and actual shot continuity.'),
 ('director_preferences','results/horse422/REQUEST.md','Reuse footage; avoid expensive unnecessary renders; tail before other new work.'),
 ('references','results/sikh374/LANDING_ACCEPTANCE.json','Exact accepted motion80 and its limits.'),
 ('controls','results/horse422/knowledge-task.json','Fresh covered source/input bindings and accepted Pashtun authority.'),
 ('constraints','results/horse422/EDIT_STRATEGY.md','Frozen media only; no new native correction authority or release pass.'),
]
for category, path, statement in specs:
    sources.append(dict(id=category,category=category,binding=bind(path),status='adopted',required=True,
                        statement=statement,scope='This requested frozen-media context assembly only.'))
reqs = [
 dict(id='picture',criterion='Replace old leader frames276..356 with all92 original24fps accepted frames; retain other source pictures and a whole-horse vertical crop.',modes=['timed_images','technical'],director_av=False),
 dict(id='sound',criterion='Preserve selected music identity/gain, continue it for11 added frames and align horse contacts; keep protected Pashtun join PCM exact.',modes=['technical'],director_av=False),
 dict(id='scope',criterion='No new native render/asset work, reset of exhausted grants, production acceptance or concealment of the open tail/leader/crowd state.',modes=['authority','technical'],director_av=False),
 dict(id='playback',criterion='Director judges continuity, crop, musical flow and audible event synchronization in the two complete context cuts.',modes=['direct_motion','direct_audio'],director_av=True),
]
refs = []
for ident,path,role,requirements in [
 ('accepted_rear','.runtime/art-direction/sikh373-review-c80/full-rear-with-landing.mp4','exact_asset',['picture']),
 ('sikh_context','.runtime/art-direction/series01-sikh319/delivery-19/sikh-29s.mp4','source_evidence',['picture']),
 ('pashtun','.runtime/art-direction/series01-finish248/delivery01/pashtun-20s.mp4','exact_asset',['picture','sound']),
 ('music','artifacts/imports/suno-theme-01/original/Harmonic Release.wav','exact_asset',['sound']),
]:
    refs.append(dict(id=ident,binding=bind(path),role=role,authority='Existing Director-supplied/accepted context; scope stated in EDIT_STRATEGY.',scope='Reuse existing content in requested context edit.',fidelity='Exact source identity; original action speed; disclosed crop/encode only.',allowed_variation='Assembly, vertical presentation and local event synchronization described in strategy.',not_authority='No new character identity, music selection, native authoring, universal asset or release acceptance.',aspects=[dict(id='use',instruction='Use only within the declared frozen-media editorial scope.',requirements=requirements)]))
ids=[r['id'] for r in reqs]
lensmap={'story_performance':['picture','playback'],'camera_editorial':['picture','playback'],
         'animation_physics':['picture'],'anatomy_contact':['picture'],
         'effects_environment':['picture'],'sound_music':['sound','playback'],
         'production_reuse':['scope','picture','sound']}
beats=[dict(id='assembly',audience_read='Understand and feel the whole current Sikh passage and its connection after Pashtun, with the actual accepted rear.',framing='Existing portrait scenes; whole-horse center crop of accepted square rear, reviewed across all action frames.',lenses={n:dict(applies=True,why={'animation_physics':'Preserve exact accepted speed and phase/contact ordering.','anatomy_contact':'Vertical crop must retain the accepted visible chest and legs.','effects_environment':'Review background/cut changes; do not conceal diagnostic-camera differences.','sound_music':'Continuous chosen track and correctly timed reused horse events.','production_reuse':'Frozen-source assembly, no native or artistic-grant reset.'}.get(n,'Keep causal story and full-cut camera/music continuity legible.'),requirements=lensmap[n]) for n in ep.LENSES})]
derivations={r['id']:dict(beats=['assembly'],lenses=[n for n,v in lensmap.items() if r['id'] in v],derivation=r['criterion'],origin='director' if r['id'] in ['picture','scope'] else 'craft_inference',priority='quality_floor',reference_ids=[x['id'] for x in refs]) for r in reqs}
km={o['id']:dict(requirements=['scope','picture','sound'],reason='Apply inherited knowledge as reuse/revalidation constraints; this edit does not declare old supporting defects fixed or reopen native construction.') for o in packet['obligations']}
direction=dict(intent='Assemble Sikh and Pashtun–Sikh music context cuts with accepted motion80 using existing rendered media.',deliverable_id='director422-existing-media-context-cuts',references=refs,protected=['Original80 motion/surface and exact candidate','Pashtun20s master and unfaded join PCM','All prior task limits and failed evidence'],beat_intents={'assembly':'See the full existing Sikh sequence and the current combined sequence with accepted rear and music.'},context_sources=sources,knowledge_task='results/horse422/knowledge-task.json',knowledge_digest=packet['packet_digest'])
brief=dict(schema=1,route='production',intent=direction['intent'],audience_result=beats[0]['audience_read'],strategy='Frozen existing-media edit per EDIT_STRATEGY; no native construction.',early_proof='Inspect vertical rear crop and edit boundaries; prove source identity and timeline before final encode.',scope='Requested context packaging only. No principal/leader/crowd/horse-asset or release approval.',exclusions='Native changes, new renders, tail repair, providers, spending, cloud, publication, final AV judgment.',open_decisions=[],offline_only=False,frozen_evidence_only=True,protected=direction['protected'],source_bindings={s['id']:s['binding'] for s in sources},knowledge_task=direction['knowledge_task'],knowledge_digest=direction['knowledge_digest'],requirements=reqs,knowledge_mapping=km,capabilities={'image':True,'timed_images':True,'technical':True,'authority':True,'direct_motion':False,'direct_audio':False},references=refs,reference_plan={r['id']:dict(reference_digest=pk.digest(r),application='Reuse exact source within existing-media scope; no new source acceptance.') for r in refs})
brief['expert_plan']=dict(version=1,beat_intents=direction['beat_intents'],beats=beats,realizations={rid:{**v,'method':'Reframe/resequence existing encoded/raw image sources and synchronize existing local audio; no Blender.','interfaces':['old leader276..356 replacement','accepted276..367 full action','crowd resume357','Pashtun20s join'], 'early_proof':brief['early_proof'],'failure_condition':'Missing/cropped body, wrong frame mapping, altered protected source, mistimed contact, unsupported readiness claim.','reopen_when':'Changed camera/crop, source, timing or content.'} for rid,v in derivations.items()},challenge=dict(plan_digest='__PARENT_COMPUTES__',intent_coverage={'assembly':dict(reason='Both requested complete music context cuts; tail next is planned but cannot consume exhausted native allowance.',requirements=ids)},cross_discipline_conflicts='Square diagnostic framing cannot silently be called final story integration; preserve whole horse in portrait and disclose current context status.',omission_probe='Check cut boundaries, music continuation, source protection, tail limitation and old leader/crowd/protagonist work still pending.',scope_tradeoff='No Blender render for context assembly; not a completed production shot.',open_issues=[]))
c=wf.Controller(ROOT,'.runtime/factory-entry.sqlite3')
state=c.create(TASK,'production',authority,'horse422-editorial-create',0,direction,mode='frozen_evidence',admission='horse422-integrated-request')
save('editorial-direction',direction)
for step in pp.STEPS:
    p=c.packet(TASK)
    if step=='GROUNDING':
        data=dict(uses={s['id']:dict(disposition='apply',reason=s['statement'],implication=s['scope']) for s in sources},knowledge_uses={o['id']:o['action']+' Applied as frozen-source reuse and honest review boundary; no asset readiness inherited.' for o in packet['obligations']},reconciliation='Director422 requests context packaging; no construction grant. Accepted80 action inserted, older surrounding footage disclosed; existing native tasks unchanged.',unresolved=[])
    elif step=='DERIVING':
        data=dict(requirements=reqs,beats=beats,derivations=derivations,context_mapping={s['id']:dict(requirements=ids,reason=s['statement']) for s in sources},knowledge_mapping=km)
    elif step=='STRATEGIZING':
        data=dict(brief=brief,method_choice=dict(chosen='Existing-frame splice and local audio edit.',alternatives='New full render rejected as unnecessary for requested context; old fullcut alone rejected because it lacks accepted rear.',evidence_status='observed',discriminating_test='Actual source276..356 old shot versus accepted92frames; vertical crop and source/encode controls.'),steps=[dict(id='reuse-proof',kind='proof',depends_on=[],requirements=ids,acceptance='Bound existing sources, correct timeline and full horse crop; no native authoring.'),dict(id='context-encode',kind='build',depends_on=['reuse-proof'],requirements=ids,acceptance='Two decodable music cuts with source/PCM and boundary checks; Director playback pending.')],resource_scope='One serial local encoder, source reuse, zero new native renders/cycles/provider calls.',replan_triggers='Required crop loses horse or continuity cannot be made clear without new camera; do not conceal defects or start native work.')
    else:
        data=None
    result=dict(input_digest=p['planning_input_digest'],outcome='complete',artifact=data) if data is not None else dict(input_digest=p['planning_input_digest'],outcome='admit',checks={f:dict(status='PASS',observation={'authority':'Editorial display/edit requested; native task315/80 remains exhausted.','method':'Complete old81-frame leader shot replaced by accepted92frames; no repeated old rear.','interfaces':'11-frame extension shifts downstream picture/effects; continuous source music extended, Pashtun preserved.','reference_roles':'Exact accepted motion is reused, while surrounding old footage is context, not accepted new appearance.','efficient_quality':'No new scene render for this requested context review.'}.get(f,'Original request and EDIT_STRATEGY constrain this frozen-media edit; direct AV stays pending.'),comparison='Compared original422 direction,421 shot envelope, exact374 acceptance and current knowledge; no scope reset or whole-film pass.',source_ids=[s['id'] for s in sources]) for f in pp.FACETS},strongest_counterexample='A valid edit can still expose diagnostic-camera/background discontinuity; show honestly as requested context, not final integration.',issues=[])
    save('stage-'+step.lower(),result)
    state=c.submit(TASK,p['actor'],p['ticket'],result,'horse422-'+step.lower())
save('editorial-admitted-state',{'task':TASK,'stage':state['stage'],'cycle':state['cycle'],'max_corrections':state['max_corrections'],'mode':state['mode'],'fingerprint':state.get('fingerprint')})
print(json.dumps({'task':TASK,'stage':state['stage'],'max_corrections':0,'native_authority':False}))
