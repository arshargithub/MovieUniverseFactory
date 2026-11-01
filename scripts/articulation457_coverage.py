"""Scoped flag-view/probe admission; not a perceptual judge or OS boundary."""
import hashlib


def require_flag_views(recipes):
    views={r.get('view') for r in recipes if r.get('operation')=='nihang_frames'}
    if not {'flag363','flag363_reverse','leader_fullrear455'}<=views:
        raise ValueError('FLAG_REVIEW_MISSING_WHOLE_PENNANT_VIEWS')
    if not any(r.get('view')=='flag363' and r.get('frames')==[333] for r in recipes):
        raise ValueError('FLAG_REVIEW_COVERAGE_PROBE_REQUIRED')


def require_probe(root, receipt, binding):
    if receipt.get('status')!='PASS_SCOPED_VIEW_COVERAGE' or receipt.get('frame')!=333 or receipt.get('image')!=binding:
        raise ValueError('FLAG_REVIEW_ACTUAL_PROBE_INSPECTION_REQUIRED')
    path=root/binding['path']
    if hashlib.sha256(path.read_bytes()).hexdigest()!=binding['sha256']:
        raise ValueError('FLAG_REVIEW_PROBE_STALE')
    # Receipt truth still requires actual agent inspection; no image semantics
    # or Director motion/audio acceptance is inferred by this structural check.
