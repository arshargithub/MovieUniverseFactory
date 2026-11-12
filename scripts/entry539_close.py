"""Freeze actual editorial evidence; keep Director AV and native art separate."""
import json
from pathlib import Path
from movie_factory import production_knowledge as p, production_workflow as w
from movie_factory import review_metadata456 as metadata

R=Path.cwd(); D=R/'results/entry539'; O=R/'.runtime/art-direction/sikh539-integration'
T='sikh539-approved-shot-integration'
def bind(q):
    q=R/q if isinstance(q,str) else q
    return dict(path=str(q.relative_to(R)),sha256=p.file_hash(q))
def save(name,value):
    q=D/name; text=json.dumps(value,indent=2)+'\n'
    if q.exists(): assert q.read_text()==text, name
    else: q.write_text(text)

def main():
    C=w.Controller(R,'.runtime/factory-entry.sqlite3'); s=C.state(T); b=s['brief']
    proof=json.loads((D/'POSTENCODE_TECHNICAL.json').read_text())
    assert proof['decoded_picture_identity']['all_decoded_frame_hashes_match_original_segments']
    packet=json.loads((D/'knowledge-packet.json').read_text())
    specific={
      'authority':'Exact539acceptance applies to775mounted picture; new task is consuming editorial work only. Original native335cycle775/max776and prior422task unchanged.',
      'strategy':'Early join registration rejected same-number252..391replacement because it would delete greeting and response. Correct splice preserves615old frames and116accepted frames.',
      'visual_gate':'Actual postencode sheets and full-width labels inspected; no image sample is called direct playback. Source has exact539acceptance; unfinished cast remains context.',
      'anticipation':'Tested lost greeting, stale rear, wrong source labels, old audio clock and old horse hits. Actual brace timing292was rejected and corrected to observed plant300.',
      'stopping':'One initial downstream media assembly, no native renewals or extra LLM calls. Human full-speed evaluation remains pending; no iterative body/camera construction.',
      'versioning':'Accepted native masters/source hashes preserved. V1mix and pending metadata retained; v2audio and verified metadata are derivatives, not overwritten evidence.',
      'economics':'No native rendering, remote provider or spending;615old picture frames reused,116already accepted frames consumed. This is not a claim of token savings.',
      'sound':'Existing music and engine/friction source retained; downstream picture/effects shift24frames. Horse hits rebuilt at actual contact clocks, no old horse stem. No clipping in actual v2PCM; listening pending.',
      'au_audio':'Separate original native clocks, edit indices and audio samples. Correct brace plant300is output324; strike289is313; landing342/343is366/367. Signal timing is not audible quality.',
      'rights':'All reused five CC0source-file hashes and local source provenance checked. No new tool/model or rights trial, download, generation or publication.',
      'current_state':'Pashtun exact20s source authority/content bound. All480decoded Pashtun clean frames match protected source; unfaded PCM retained. No final release approval.',
      'sikh_scope':'Sikh-only editorial integration; recurring principal remains proxy. No Gurkha, new identity, body, turban, crowd or whole-leader readiness claim.',
      'render_profile':'H2641080x1920at24fps;731Sikh and1211combined clean frames fully decoded. Review gutter118pixels below picture; no native render profile changed.',
      'cache_safety':'Read only frozen render PNGs/source manifests and existing audio. No Blender, handler load, cache mutation or protected master overwrite.',
      'narrative':'Full existing respectful greeting, leader permission, crowd response and horizon departure retained; no new story or voice decision.',
      'narration_a':'Existing accepted Pashtun voice/quote treatment preserved through exact source and unfaded audio; no old A/Bproposal used as new narration authority.',
      'quotation':'Existing accepted Pashtun quotation visuals unchanged; no new wording, attribution or visual design.',
      'captions':'Existing text/caption treatment unchanged. Technical frame gutter adds feedback metadata, not release subtitles.',
      'music_reference':'Same selected Harmonic Release source, fixed gain and contiguous60.18..90.638333interval; no alternate generation or music reselection.',
      'au_staging':'Inspected retained greeting274to approved wide252, close strike289and settled367to original crowd357. All interfaces have explicit edit clocks.',
      'standing_ops528':'No headroom/recovery exception used for native work; original finite limits preserved. Administrative issue does not grant art acceptance.',
      'posed_interface528':'Preserved exact accepted posed action rather than new neutral-pose fitting; contact clocks inspected from actual posed render and source inventory.',
      'native_precision528':'No native coordinates, orientation, precision or handlers changed. Existing native source readback only supports contact timing; it is not new authoring.'
    }
    frozen={
      'construction_interfaces':'character/cloth/prop geometry and contact',
      'reuse_envelope':'accepted mounted rendered performance',
      'vehicle_response':'existing bike/wheel/rider motion',
      'animal_coordination':'accepted horse/rider rearing',
      'crowd_support':'existing unfinished crowd response',
      'drainage_use':'existing ditch/drainage terrain',
      'representation':'existing identities/cloth/skin',
      'anatomy':'accepted mounted source and unfinished principal anatomy',
      'motion':'accepted full action at24fps',
      'secondary':'accepted flag/reins/tail and old scene wind',
      'look':'current picture grading/materials',
      'au_reference':'exact accepted775render reference role',
      'au_deformation':'accepted image deformation',
      'au_performance':'accepted performance speed/phase order',
      'au_contact':'accepted hand/prop/hoof source picture',
      'au_surface':'unchanged surface texture and lighting',
      'au_reuse':'exact rendered-source reuse',
      'sikh_cloth':'single-cloth turban/face-cover stand-in',
      'sikh_motion':'existing approach/stop/greeting/departure',
      'sikh_geography':'existing Punjab night fields/hill/trail'
    }
    ev=[bind(D/'ROOT_ENCODED_OBSERVATIONS.md'),bind(D/'POSTENCODE_TECHNICAL.json'),bind(D/'timeline.json'),bind(D/'audio-timing-v2.json'),bind(D/'ACCEPTANCE539.json')]
    checks=[]
    for row in packet['obligations']:
        key=row['id']
        obs=specific.get(key)
        if obs is None:
            assert key in frozen,key
            obs=f'Frozen scope: {frozen[key]}. Exact registered source-frame reuse verified; no construction/change or new artistic qualification of this domain. Inherited limitations remain excluded from readiness.'
        checks.append(dict(id=key,kind=row['check_kind'],status='PASS',observation=obs,action_taken=obs,evidence=ev))
    kr=dict(packet_digest=packet['packet_digest'],checks=checks,hypotheses=[
      dict(prediction='Naive same-number substitution deletes greeting/response.',observation='Actual old275greeting and old368crowd are distinct from native252/368;24frames would be lost at both joins.',response='Registered615retained old frames plus116accepted, verified actual joins.',result='resolved'),
      dict(prediction='Visual prep start is not necessarily contact.',observation='Native292is lifted; actual299/300images and landmark readback establish plant300.',response='Retained v1; v2retimes brace to output324while accepted picture unchanged.',result='resolved'),
      dict(prediction='Lossless concat may change packet bytes without changing picture.',observation='Keyframe packets gained parameter-set bytes; all1211decoded frame hashes equal original480plus731segments.',response='Use decoded identity rather than failing packet-only hypothesis.',result='resolved')],adjacent_regressions='Whole old greeting/crowd/departure retained; exact clean Pashtun and Sikh segment decoded-frame identity. Actual label and cut sheets inspected. Human AV and inherited cast finish pending.',stopping_reason='Complete authorized frozen-media integration prepared for manual Director313AV; no native edits or asset promotion. Strict automated delivery remains a separate technical gate.')
    save('knowledge-review.json',kr);kg=p.check_review(R,packet,kr);save('knowledge-gate.json',kg);assert kg['ready_for_review'],kg
    candidate=dict(version='539-approved775-context',artifacts={'sikh-review':bind(O/'sikh-review.mp4'),'combined-review':bind(O/'combined-review.mp4')})
    cd=p.digest(candidate);plan=b['expert_plan']['challenge']['plan_digest']
    applications={
      'picture':'Registered old1..275 + approved252..367 + old368..707; source-hash and actual join/frame-label checks,731frames24fps.',
      'sound':'Retained song/engine/friction; explicit sample clock; observed plant300replaces provisional292; no duplicates/clips.',
      'scope':'Read-only frozen source consumption; no native work, grants, providers, spend, uploads or broad art promotion.',
      'playback':'Prepare full clips and exact pending manual Director AV scope; no agent direct-motion/audio pass.'}
    uses={r['id']:dict(reference_digest=p.digest(r),application=applications['sound' if r['id'] in ['music','sound_sources']else 'picture'])for r in b['references']}
    builder=dict(fingerprint=s['fingerprint'],candidate=candidate,requirement_uses={k:dict(plan_digest=plan,application=v)for k,v in applications.items()},reference_uses=uses)
    save('editorial-execution.json',builder)
    if s['stage']=='EXECUTING':
        packet2=C.packet(T);s=C.submit(T,packet2['actor'],packet2['ticket'],builder,'entry539-editorial-builder')
    evidence={k:dict(binding=bind(D/name),mode=mode,candidate_digest=cd,scope=desc)for k,name,mode,desc in [
      ('frames','ROOT_ENCODED_OBSERVATIONS.md','timed_images','Actual encoded cut/label/phase review, source-bound; not playback.'),
      ('technical','POSTENCODE_TECHNICAL.json','technical','All1211clean decoded frame identity and v2PCM levels.'),
      ('timeline','timeline.json','technical','Complete source registration, greeting/response preservation and615old+116accepted frames.'),
      ('sound','audio-timing-v2.json','technical','Actual contact clocks/native-output-sample mapping; no listening claim.'),
      ('authority','DIRECTOR539.md','authority','Downstream consuming integration and exact prior approval; no native/model/spend authority.') ]}
    verdicts=[dict(id=k,status='PASS',observation=v,comparison=b['requirements'][i]['criterion'],evidence=['frames','technical','timeline','sound','authority'])for i,(k,v)in enumerate(list(applications.items())[:3])]
    verdicts.append(dict(id='playback',status='NOT_RUN',observation=applications['playback'],comparison='Director313owns actual full-speed audiovisual judgment.',evidence=[]))
    refobs={
      'accepted_mounted':'Exact775native252..367source retained at24fps; extra ending review handle trimmed. Actual strike/land source frames unchanged; no new pose/crop.',
      'existing_sikh':'Old1..275and368..707all retained, in order. Original92frame leader slot replaced with116accepted frames; downstream picture/effects shifted24frames.',
      'pashtun':'All480decoded clean frames match protected20s source. Original unfaded20sPCM retained; no new render, narration or grade.',
      'music':'Exact selected source/gain retained, contiguous60.18..90.638333interval; no tempo warping or generation. Human perceived mix remains pending.',
      'sound_sources':'Local admittedCC0files hash-verified; same hoof/body/neigh sources, retimed contacts. No old horse stem under replacement.'}
    refs={r['id']:dict(reference_digest=p.digest(r),observation=refobs[r['id']],comparison=r['fidelity']+' Within exact consuming scope; Director AV pending.',evidence=['frames','technical','timeline','sound','authority'],aspects=[dict(id=a['id'],status='NOT_RUN'if a['id']=='director_playback'else'PASS',observation=applications['playback']if a['id']=='director_playback'else refobs[r['id']])for a in r['aspects']])for r in b['references']}
    review=dict(fingerprint=s['fingerprint'],candidate_digest=cd,evidence=evidence,checks=verdicts,reference_checks=refs,audience_read='Complete current Sikh sequence with accepted mounted command; Pashtun combined context included. Cast/environment completion not asserted.',strongest_counterexample='Metadata, exact reuse and technically aligned attacks do not establish emotionally effective full-speed continuity or perceived mix. Unfinished principal/crowd remains visible.',adjacent_review='Source-exact615old/116accepted frames, protected480Pashtun clean decoded frames; actual joins/gutters inspected. No native body/cloth/hand/camera changes.',open_visible_defects=[],out_of_scope_known_limitations=['Sikh principal is proxy','Crowd/environment and whole-leader finishing remain separate','Director full-speed continuity, sound and balance judgment pending'],intent_checks={'integration':dict(status='PASS',scope='supported_evidence_only',observation='Both complete contexts contain source-exact accepted action and retained greeting/response/departure with continuous theme and contact-clock effects.',comparison='Original539consuming editorial scope; not whole-scene or release approval.',evidence=['frames','technical','timeline','sound','authority'])},planning_gaps=[])
    save('editorial-review.json',review)
    if s['stage']=='REVIEWING':
        packet2=C.packet(T);s=C.submit(T,packet2['actor'],packet2['ticket'],review,'entry539-editorial-review')
    assert s['stage']=='READY_FOR_DIRECTOR_AV',s['stage']
    # Explicit313manual AV queue, not a fabricated strict/current delivery receipt.
    queue=dict(schema=1,status='AWAITING_DIRECTOR_AV',task=T,candidate=candidate,review_metadata=[bind(D/'sikh-metadata-verified.json'),bind(D/'combined-metadata-verified.json')],requirements=b['requirements'],protected_masters={'native':bind('.runtime/factory-native/entry536-c774-afterDiag/scene.blend'),'pashtun':bind('.runtime/art-direction/series01-finish248/delivery01/pashtun-20s.mp4')},agent_review=bind(D/'editorial-review.json'),knowledge_gate=bind(D/'knowledge-gate.json'),pending_judgments=['Full-speed integrated continuity and pace','Perceived strike/hoof/engine sync and balance','Overall audiovisual integration'],source_acceptance=bind(D/'ACCEPTANCE539.json'),artistic_acceptance=False,production_acceptance=False,manual_policy='docs/knowledge/review_control/README.md Director313; no strict deliver receipt or automated art qualification is claimed.')
    metadata.validate_queue(R,queue)
    save('director-queue.json',queue)
    try:
        receipt=C.deliver(T,'entry539-editorial-deliver')
        save('controller-delivery.json',receipt)
    except (ValueError,KeyError) as exc:
        save('DELIVERY_LIMITATION.json',dict(error=str(exc),task=T,stage=s['stage'],scope='Current generic quality511handoff expects a native quality contract even for admitted frozen-evidence editorial integration. No policy disabled, alternate database, forged receipt, repin, native promotion or new correction task used.',disposition='Director313manual AV queue retains exact artifacts/evidence and technical limitation. Production/asset/readiness and final release not approved. Native guard repair is separate future engineering work.'))
    print(json.dumps(dict(stage=s['stage'],knowledge_obligations=len(checks),manual_queue='results/entry539/director-queue.json',native_cycles_unchanged=True)))

if __name__=='__main__': main()
