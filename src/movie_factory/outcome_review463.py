"""Reference-paired outcome claims; structural enforcement, not visual judgment."""
from . import production_knowledge as pk, review_control as rc
from .production_governance import need


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def contract(root, brief):
    use = brief.get('outcome_review463')
    if use is None:
        return None  # Immutable legacy contracts are not retroactively admitted.
    need(use.get('version') == 1, 'OUTCOME463_VERSION')
    rc.binding(root, use['manifest'])
    m = pk.read_json(root, use['manifest']['path'])
    need(m.get('version') == 1, 'OUTCOME463_MANIFEST_VERSION')
    rc.binding(root, m['authority'])
    anchors = rc.unique(m['anchors'])
    for a in anchors.values():
        need(_text(a.get('assertion')) and _text(a.get('source_excerpt')),
             'OUTCOME463_ANCHOR_ASSERTION')
        rc.binding(root, a['source'])
        need(a['source_excerpt'] in rc.path(root, a['source']['path']).read_text(),
             'OUTCOME463_ANCHOR_EXCERPT')
    claims = rc.unique(m['claims'])
    need(len({(c['criterion'], c['cell']) for c in claims.values()}) == len(claims),
         'OUTCOME463_COLLAPSED_CLAIMS')
    refs = rc.unique(brief['references'])
    for c in claims.values():
        need(c.get('anchor') in anchors and _text(c.get('positive_feature')) and
             _text(c.get('phase')) and _text(c.get('subject')), 'OUTCOME463_POSITIVE_CLAIM')
        need(c.get('reference') in refs, 'OUTCOME463_REFERENCE')
        need(c.get('reference_binding') == refs[c['reference']]['binding'],
             'OUTCOME463_REFERENCE_BINDING')
        need(c.get('reference_role') == refs[c['reference']]['role'],
             'OUTCOME463_REFERENCE_ROLE')
        for name in ('reference_frames', 'candidate_frames'):
            need(c.get(name) and all(type(f) is int for f in c[name]) and
                 len(set(c[name])) == len(c[name]), 'OUTCOME463_PHASE_FRAMES')
        need(c.get('views') and all(_text(v) for v in c['views']), 'OUTCOME463_VIEWS')
    selected = use.get('claims', [])
    need(selected and len(set(selected)) == len(selected) and set(selected) <= set(claims),
         'OUTCOME463_CLAIM_SCOPE')
    need(use.get('level') in {'target', 'pose', 'integration'}, 'OUTCOME463_LEVEL')
    if use['level'] == 'integration':
        need(set(selected) == set(claims), 'OUTCOME463_INTEGRATION_OMISSION')
    criteria = rc.unique(brief['production_contract397']['criteria'])
    for ident in selected:
        c = claims[ident]
        need(c['criterion'] in criteria and c['cell'] in criteria[c['criterion']]['cells'],
             'OUTCOME463_TYPED_CELL_MAPPING')
        need(criteria[c['criterion']]['kind'] == 'judgment' and
             not criteria[c['criterion']]['human_av'], 'OUTCOME463_JUDGMENT_OWNER')
        need(criteria[c['criterion']]['anchor'] == anchors[c['anchor']]['assertion'],
             'OUTCOME463_WEAKENED_ANCHOR')
        for veto in c.get('measurement_vetoes', []):
            need(veto in criteria and criteria[veto]['kind'] == 'measurement',
                 'OUTCOME463_MEASUREMENT_VETO')
    return m


def reconcile(root, old, new, authority):
    """No silent removal/rewriting after the first reviewed outcome contract."""
    prior = old.get('outcome_review463')
    if not prior:
        return
    current = new.get('outcome_review463')
    need(current is not None, 'OUTCOME463_CONTRACT_DROPPED')
    if prior['manifest'] == current['manifest']:
        return
    amendment = current.get('amendment')
    need(amendment is not None, 'OUTCOME463_CHANGED_OUTCOME')
    rc.binding(root, amendment)
    a = pk.read_json(root, amendment['path'])
    need(a.get('decision') == 'approve_outcome_amendment463' and
         a.get('old') == prior['manifest'] and a.get('new') == current['manifest'] and
         a.get('human_source') == authority and _text(a.get('reason')),
         'OUTCOME463_AMENDMENT_AUTHORITY')
    rc.binding(root, authority)


def review(root, brief, candidate, result, subset=None):
    m = contract(root, brief)
    if m is None:
        return
    use = brief['outcome_review463']
    claims = rc.unique(m['claims'])
    chosen = [claims[k] for k in use['claims']
              if subset is None or claims[k]['criterion'] in subset]
    checks = rc.unique(result.get('contract_checks397', []))
    evidence = result.get('evidence', {})
    for c in chosen:
        need(c['criterion'] in checks, 'OUTCOME463_MISSING_CHECK')
        cells = rc.unique(checks[c['criterion']].get('cells', []))
        need(c['cell'] in cells, 'OUTCOME463_MISSING_CELL')
        cell = cells[c['cell']]
        if cell['status'] in {'NOT_RUN', 'UNKNOWN'} and not cell.get('comparison463'):
            continue  # Existing typed aggregate gate prevents an artistic PASS.
        p = cell.get('comparison463')
        need(isinstance(p, dict) and p.get('claim') == c['id'] and
             p.get('manifest') == use['manifest'], 'OUTCOME463_COMPARISON_REQUIRED')
        need(p.get('reference_frame') in c['reference_frames'] and
             p.get('candidate_frame') in c['candidate_frames'] and
             p.get('view') in c['views'], 'OUTCOME463_WRONG_PHASE_OR_VIEW')
        need(p.get('reference_source') == c['reference_binding'],
             'OUTCOME463_WRONG_REFERENCE_SOURCE')
        rc.binding(root, p['reference_source'])
        for key in ('observed', 'largest_mismatch', 'projection_limits'):
            need(_text(p.get(key)), 'OUTCOME463_ACTUAL_OBSERVATION')
        need(p.get('mismatch_status') in {'none', 'optional', 'blocking'},
             'OUTCOME463_MISMATCH_DISPOSITION')
        need(cell['status'] != 'PASS' or p['mismatch_status'] != 'blocking',
             'OUTCOME463_KNOWN_DEFECT_PASS')
        for key in ('reference_image', 'paired_image'):
            need(isinstance(p.get(key), dict), 'OUTCOME463_PAIRED_EVIDENCE')
            rc.binding(root, p[key])
        ident = p.get('candidate_image')
        need(ident in cell.get('evidence', []) and ident in evidence,
             'OUTCOME463_PAIRED_EVIDENCE')
        e = evidence[ident]
        need(e.get('mode') == 'image' and e.get('candidate_digest') == pk.digest(candidate),
             'OUTCOME463_CANDIDATE_EVIDENCE')
        rc.binding(root, e['binding'])
        sample = p.get('candidate_sample')
        need(sample is not None, 'OUTCOME463_SAMPLE_REQUIRED')
        rc.binding(root, sample)
        s = pk.read_json(root, sample['path'])
        need(s.get('frame') == p['candidate_frame'] and s.get('view') == p['view'] and
             s.get('image') == evidence[p['candidate_image']]['binding'],
             'OUTCOME463_SAMPLE_MISMATCH')
        need(s.get('native') in candidate['artifacts'].values(), 'OUTCOME463_NATIVE_OWNER')
        rc.binding(root, s['native'])
        rc.binding(root, s['frame_manifest'])
        rows = pk.read_json(root, s['frame_manifest']['path'])
        rows = rows['frames'] if isinstance(rows, dict) else rows
        matches = [r for r in rows if r['frame'] == s['frame'] and r['view'] == s['view']]
        need(len(matches) == 1, 'OUTCOME463_FRAME_MANIFEST')
        row = matches[0]
        path = row.get('path') or str(rc.path(root, s['frame_manifest']['path']).parent
                                      .relative_to(root) / row['file'])
        need(s['image'] == dict(path=path, sha256=row['sha256']),
             'OUTCOME463_IMAGE_NOT_IN_MANIFEST')
        # A measured veto is additive; its scope/space and calibrated bound live
        # in the existing measurement criterion, never in a generated prose score.
        for criterion in c.get('measurement_vetoes', []):
            need(subset is None or criterion in subset, 'OUTCOME463_UNTESTED_MEASUREMENT_VETO')
            need(criterion in checks and checks[criterion]['status'] == 'PASS'
                 if cell['status'] == 'PASS' else criterion in checks,
                 'OUTCOME463_MEASUREMENT_VETO')


def proof_conditions(brief, criteria, result):
    use = brief.get('outcome_review463')
    if not use:
        return {}
    checks = [x for x in result['contract_checks397'] if x['id'] in criteria]
    comparisons = [c['comparison463'] for x in checks for c in x['cells']
                   if c.get('comparison463')]
    return dict(outcome463=dict(manifest=use['manifest'],
                               claims=[p['claim'] for p in comparisons],
                               comparisons=comparisons, criteria=sorted(criteria), level=use['level']))


def compatible_proof(brief, conditions, required_claims):
    use = brief.get('outcome_review463')
    if not use:
        return
    p = conditions.get('outcome463', {})
    need(p.get('manifest') == use['manifest'] and
         set(required_claims) <= set(p.get('claims', [])), 'OUTCOME463_PROOF_OVERCLAIM')


def handoff(root, brief, queue):
    use = brief.get('outcome_review463')
    if not use:
        return
    need(use['level'] == 'integration', 'OUTCOME463_HANDOFF_NOT_INTEGRATED')
    b = queue.get('outcome_review463')
    need(b is not None, 'OUTCOME463_HANDOFF_REVIEW_REQUIRED')
    rc.binding(root, b)
    r = pk.read_json(root, b['path'])
    need(r.get('status') == 'PASS_SCOPED_IMAGES' and r.get('manifest') == use['manifest']
         and r.get('clip') == queue['candidate']['clip'], 'OUTCOME463_HANDOFF_BINDING')
    review(root, brief, r['candidate'], r)
    checks = rc.unique(r['contract_checks397'])
    m = contract(root, brief)
    for c in m['claims']:
        cells = rc.unique(checks[c['criterion']]['cells'])
        need(checks[c['criterion']]['status'] == 'PASS' and
             cells[c['cell']]['status'] == 'PASS', 'OUTCOME463_HANDOFF_CRITICAL_FAILURE')


def phase_handoff(root, brief, queue):
    """Explicit narrow human-AV review; never an integration or motion PASS."""
    use = brief.get('outcome_review463')
    need(use is not None and use['level'] in {'target','pose'}, 'OUTCOME466_NOT_PHASE')
    w = brief.get('work_unit', {})
    expected = dict(unit=w.get('id'), phase=w.get('phase'),
                    outcome=w.get('primary_outcome'), claims=use['claims'])
    need(all(expected.values()) and queue.get('phase_scope') == expected,
         'OUTCOME466_SCOPE_MISMATCH')
    need(queue.get('status') == 'AWAITING_DIRECTOR_PHASE_AV' and
         not queue.get('open_visible_defects') and queue.get('pending_human_judgments'),
         'OUTCOME466_PHASE_NOT_READY')
    need(queue.get('out_of_scope_unaccepted'), 'OUTCOME466_UNACCEPTED_CONTEXT_REQUIRED')
    b=queue.get('outcome_review463');need(b is not None,'OUTCOME466_REVIEW_REQUIRED');rc.binding(root,b)
    r=pk.read_json(root,b['path'])
    need(r.get('status')=='AWAITING_DIRECTOR_PHASE_AV' and
         r.get('manifest')==use['manifest'] and r.get('clip')==queue['candidate']['clip'],
         'OUTCOME466_BINDING')
    review(root,brief,r['candidate'],r)
    m=contract(root,brief);checks=rc.unique(r['contract_checks397'])
    for c in m['claims']:
        if c['id'] not in use['claims']:continue
        cell=rc.unique(checks[c['criterion']]['cells'])[c['cell']]
        need(cell['status']=='NOT_RUN' and cell.get('comparison463') and
             cell['comparison463'].get('mismatch_status') in {'none','optional'},
             'OUTCOME466_UNJUDGED_OR_BLOCKED')
        for veto in c.get('measurement_vetoes',[]):
            need(checks[veto]['status']=='PASS','OUTCOME466_MEASUREMENT_VETO')
    poses=w.get('appearance_proof',{}).get('poses',[])
    need(poses and r.get('frames')==list(range(min(poses),max(poses)+1)),
         'OUTCOME466_PHASE_COVERAGE')
    need(set(w['appearance_proof']['views']) <= set(r.get('checked_views',[])),
         'OUTCOME466_VIEW_COVERAGE')

