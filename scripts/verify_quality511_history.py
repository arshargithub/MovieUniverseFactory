"""Read-only history verification and exact-rejected-identity controls.

Does not run an image/video model, Blender, playback, or infer a defect from pixels.
The Director/audit label is an input. Good structure with false visual statements
remains the separate semantic negative control in test_quality_readiness511.py.
"""
import argparse
import json
from pathlib import Path
from movie_factory import production_knowledge as pk, production_contracts as pc, review_control as rc


def verify(root, catalog):
    rows = catalog['cases']
    assert len({r['id'] for r in rows}) == len(rows) == catalog['case_count']
    results = []
    rc.binding(root, catalog['reference_video'])
    for case in rows:
        for b in [case['rejection_or_scope_source'], *case['media']]:
            rc.binding(root, b)
        media = next((b for b in case['media'] if Path(b['path']).suffix.lower()
                      in {'.png', '.jpg', '.jpeg', '.mp4', '.mov'}), None)
        replay = 'NOT_APPLICABLE_TO_EXACT_IDENTITY_CONTROL'
        if case['label'] == 'REJECTED_FEATURE' and case['asset_label_link'] == 'documented_exact' and media:
            brief = dict(production_contract397=dict(criteria=[dict(id='identity')]),
                         references=[dict(id='known', role='negative_control', binding=media)])
            candidate = dict(version='KNOWN_REJECTED_IDENTITY_CONTROL', artifacts={'original': media})
            try:
                pc.review(root, brief, candidate, dict(contract_checks397=[dict(id='identity', status='PASS')]))
            except ValueError as error:
                assert 'KNOWN_REJECTED_ARTIFACT' in str(error), str(error)
                replay = 'BLOCKED_KNOWN_REJECTED_ARTIFACT'
            else:
                raise AssertionError(case['id'] + ': known rejected source escaped')
        results.append(dict(id=case['id'], source_and_media_hashes='MATCH', exact_identity_control=replay,
                            visual_or_motion_judgment='NOT_RUN', held_out=False))
    return dict(case_count=len(rows), cases=results,
                exact_rejected_identity_blocks=sum(x['exact_identity_control']=='BLOCKED_KNOWN_REJECTED_ARTIFACT' for x in results),
                limits='Source custody and identity enforcement only. Labels supplied by history; no perceptual recognition accuracy or video timing validation.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--catalog', default='results/quality511/CASES.json')
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    root = Path.cwd()
    result = verify(root, json.loads(rc.path(root, args.catalog).read_text()))
    target = rc.path(root, args.output)
    target.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='cases'}))
