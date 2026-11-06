"""Offline evidence packing. Does not dispatch, grant calls or qualify a reviewer."""
import hashlib
import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'results/review512-plan'


def write(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2) + '\n')


def binding(path):
    p = ROOT / path
    return {'path': path, 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}


def media(slot, path, role, case=None):
    p = ROOT / path
    with Image.open(p) as im:
        im.verify()
    with Image.open(p) as im:
        size = list(im.size)
    return {'slot': slot, **binding(path), 'bytes': p.stat().st_size,
            'dimensions': size, 'role': role, 'case': case}


def packet(domain, criteria, items):
    assert len(items) <= 8
    assert all(i['bytes'] <= 12_000_000 for i in items)
    assert sum(i['bytes'] for i in items) <= 48_000_000
    # This is a local lookup specification. Source filenames are NOT model text.
    return {'domain': domain, 'model': 'Sol6.1 High', 'dispatch': 'NOT_AUTHORIZED',
            'criteria': criteria, 'media_lookup_only': items,
            'model_text': {
                'instruction': 'Judge only the stated visible claims. For each case and criterion return PASS, FAIL or NOT_RUN, visible evidence by slot and location, counterevidence, and remaining uncertainty. Hidden contact is NOT_RUN. Reference surface finish is not a film-style target. Do not infer correctness from visual similarity or from supplied references. Do not give whole-character or motion acceptance.',
                'criteria': criteria,
                'slots': [{'id': i['slot'], 'role': i['role'], 'case': i['case']} for i in items]},
            'total_bytes': sum(i['bytes'] for i in items)}


def main():
    hand = packet('static_adult_hand_wrist', {
        'fist': 'Visible palm/knuckle and finger-root geometry forms a closed grasp around the shaft, with a distinct thumb/index relationship; not isolated curled hooks or a fused thumb/index mass.',
        'wrist': 'Visible wrist connects palm and forearm without the strained angular kink of an extreme unsupported bend.',
        'contact_visibility': 'Visible enclosure/contact can be assessed; do not pass hidden surfaces.'}, [
        media('R01', 'results/review487-acceptance-set/sources/lincoln-grip.jpg', 'anatomy_reference_thumb_and_finger_form_only'),
        media('R02', 'results/review487-acceptance-set/sources/artist-grip.jpg', 'anatomy_reference_thumb_and_finger_form_only'),
        media('V11', 'results/review485-boundary/screen-media/C17.png', 'candidate', 'K21'),
        media('V22', 'results/grip494-native/review/grip508-frame276-cycle550-palmar.png', 'candidate', 'K75'),
        media('V33', 'results/grip494-native/review/grip508-frame276-cycle556-palmar.png', 'candidate', 'K31'),
        media('V34', 'results/grip494-native/review/grip508-frame276-cycle556-dorsal.png', 'candidate_same_case_other_view', 'K31'),
        media('V45', 'results/review485-boundary/screen-media/C52.png', 'candidate', 'K04')])
    base = '.runtime/art-direction/series01-facebuilder-trial-01/'
    body = packet('static_hip_compression', {
        'fold': 'At visible hip/thigh compression there is no sharp angular shelf or skin web cutting across the crease.',
        'posterior': 'Visible posterior retains buttock volume and gluteal separation rather than merging into a flattened sheet.'}, [
        media('R03', base + 'body168-hip66/reopened-standing-side.png', 'neutral_shape_reference_not_a_flexion_positive'),
        *[media(f'V{j}', base + folder + '/' + view + '.png', 'candidate', case)
          for folder, case, start in [('body166-hip62', 'K54', 51), ('body168-hip66', 'K62', 61)]
          for j, view in enumerate(['hip-front', 'half-bend-rear', 'hip-rear-right'], start)]])
    oracle = {'not_for_model': True, 'no_independent_holdouts': True, 'cases': {
        'K21': {'source': binding('results/review485-boundary/REPORT.md'), 'expected': {'fist': 'FAIL'}, 'label_role': 'Director-rejected historical regression; wrist not scored'},
        'K75': {'source': binding('results/grip507-wrist-assessment/ASSESSMENT.md'), 'expected': {'wrist': 'FAIL'}, 'label_role': 'Documented wrist rejection; fist not scored'},
        'K31': {'source': binding('results/review509-reference-audit/ACCEPTANCE.json'), 'expected': {'fist': 'PASS', 'wrist': 'PASS'}, 'label_role': 'Exact Director static acceptance; palm finish excluded, upper arm deferred, motion excluded'},
        'K04': {'source': binding('results/review485-boundary/screen-oracle.json'), 'expected': {'contact_visibility': 'NOT_RUN'}, 'label_role': 'Historical visibility control, not a whole-image rejection'},
        'K54': {'source': binding('docs/planning/SERIES_01_BODY_ASSEMBLY_BRIEF.md'), 'expected': {'fold': 'FAIL', 'posterior': 'FAIL'}, 'label_role': 'Exact166rejection; curator maps aggregate rejection to visible criteria'},
        'K62': {'source': binding('docs/planning/SERIES_01_BODY_ASSEMBLY_BRIEF.md'), 'expected': {'fold': 'PASS', 'posterior': 'PASS'}, 'label_role': '169accepts exact168static correction; curator maps acceptance to criteria, not independently human-labelled cells or perfect anatomy'}}}
    budget = {
        'status': 'PROPOSED_NOT_GRANTED', 'maximum_calls': 4,
        'derivation': '2 distinct static claim domains x 2 identical-payload fresh-context repeats = maximum4. Each first call tests semantic discrimination; its repeat tests reproducibility. No repeat increases independent sample count.',
        'schedule': ['hand_first', 'hand_repeat_if_first_matches_all_scored_cells', 'hip_first', 'hip_repeat_if_first_matches_all_scored_cells'],
        'early_stops': ['Any severe false pass stops that domain before repeat.', 'Any scored false rejection or unsupported visible PASS stops that domain before repeat.', 'Any oracle ambiguity or undecodable evidence stops affected scoring; no post-hoc relabelling to improve score.', 'Repeat disagreement fails repeatability; no majority-vote retries or prompt tuning within campaign.'],
        'independence': 'Hand and hip are different hypotheses. A stopped hand test does not authorize a revised hand prompt; the separate hip test may still run within the same total ceiling.',
        'zero_call_lanes': ['Existing source/hash/visibility/producer metadata tests', 'Phase-specific motion timing and real-video presence checks'],
        'not_covered': ['Full-speed motion fluidity', 'Audio', 'Shoulder/neck or cloth anatomy generalization', 'Unseen character/source families', 'Producer ability to repair defects'],
        'qualification': 'Not possible from this regression campaign alone. No held-out source families, no accuracy/savings estimate, no automatic acceptance-profile creation.',
        'execution_boundary': 'Existing485API allows at most2calls per grant. Do not evade with multiple grants. A single4callcampaign requires explicit finite authority and a narrow reviewed cap integration before dispatch, or an explicitly smaller admitted scope. This plan changes neither API nor grant.'}
    for name, data in [('hand-packet.json', hand), ('hip-packet.json', body), ('oracle.json', oracle), ('budget.json', budget)]:
        write(name, data)
    sources = [
        'results/review512-plan/DIRECTOR512.md', 'results/quality511/CASES.json',
        'docs/knowledge/OUTPUT_REVIEW_485.md', 'docs/knowledge/QUALITY_READINESS_511.md',
        'results/review487-acceptance-set/REPORT.md', 'results/review487-acceptance-set/manifest.json',
        'results/review489-anatomy-labels/manifest.json', 'results/review489-anatomy-labels/REPORT.md',
        'results/review492-astra-screen/REPORT.md', 'results/grip490-reference-led/SCREEN_RESULT.md',
        'src/movie_factory/output_review485.py']
    write('sources.json', [binding(p) for p in sources])
    write('verification.json', {
        'status': 'OFFLINE_PREPARATION_VERIFIED_NOT_PERCEPTUAL_QUALIFICATION',
        'domains': 2, 'unique_candidate_cases': 6, 'hand_scored_cells': 5,
        'hip_curator_mapped_cells': 4, 'held_out_families': 0,
        'packets': [{'domain': p['domain'], 'images': len(p['media_lookup_only']), 'bytes': p['total_bytes']} for p in [hand, body]],
        'files': [binding('results/review512-plan/' + n) for n in ['hand-packet.json','hip-packet.json','oracle.json','budget.json','sources.json']],
        'labels_outside_model_text': True, 'new_model_calls': 0, 'new_native_jobs': 0,
        'new_grants_or_cap_changes': 0, 'new_spending': 0,
        'limitations': 'Hash/image decoding/size checks establish transport readiness only. Historic label scopes do not supply independent expert or prospective evidence.'})
    print(json.dumps({'status': 'OFFLINE_READY', 'max_proposed_calls': 4, 'new_calls': 0,
                      'packet_bytes': [p['total_bytes'] for p in [hand, body]]}))


if __name__ == '__main__':
    main()
