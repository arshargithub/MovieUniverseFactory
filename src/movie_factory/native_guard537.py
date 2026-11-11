"""Read one registered large static-form guard, without relaxing inventory caps.

This is a source-exact transport check, never anatomy or moving-contact approval.
The full geometry report is retained unchanged. Other inputs use the ordinary
bounded reader; adding another large report requires reviewed integration.
"""
import json
import math
from pathlib import Path

from . import production_knowledge as pk, review_control as rc


EXACT = dict(
    path='.runtime/factory-native/entry536-c765-formExport/reinform532.json',
    sha256='ac1b7f479a401237d320549b1437a72832578707f39add74df77c961e09e624d',
    size=23_464_961, run='entry536-c765-formExport',
    task='sikh335-supporting-appearance', cycle=765,
    native_sha256='4d3c2444e1fb6389643eea5287d45e5ccc56f66ee2d5ea030b148f7adaf1b922',
    source_sha256='a23645deae5fda76aea4721b459bc3ebc95ec55831c44edfb9343d6b848f46a1',
    handler='de54d76d5c3e7fa5ea13d928ba50efb83aa5c313f043c11ac08cd48a9ad3de1d')


def need(ok, reason):
    if not ok:
        raise ValueError('NATIVE_GUARD537_' + reason)


def read(root, con, state, binding, native):
    from .quality_readiness511 import read as bounded
    if not isinstance(binding, dict) or binding.get('path') != EXACT['path']:
        return bounded(root, binding)
    need(state.get('task') == EXACT['task'], 'TASK')
    need(binding.get('sha256') == EXACT['sha256'], 'BINDING')
    path = rc.path(root, binding['path'])
    need(path.stat().st_size == EXACT['size'], 'SIZE')
    rc.binding(root, binding)
    row = con.execute('SELECT record FROM native_runs WHERE id=?', (EXACT['run'],)).fetchone()
    need(row is not None, 'PRODUCER')
    run = json.loads(row[0])
    need(run.get('id') == EXACT['run'] and run.get('task') == EXACT['task']
         and run.get('cycle') == EXACT['cycle'] and run.get('status') == 'RETURNED', 'PRODUCER')
    from .native_admission import engine_digest
    need(run.get('handler_digest') == EXACT['handler'] == engine_digest(), 'ENGINE')
    need(native == run['artifacts']['native']
         and native.get('sha256') == EXACT['native_sha256']
         and Path(native['path']).parent == Path(binding['path']).parent, 'NATIVE')
    for item in [native, run['parent'], run['recipe']]:
        rc.binding(root, item)
    need(run['parent']['sha256'] == EXACT['source_sha256'], 'SOURCE')
    row = con.execute('SELECT record FROM native_reviews WHERE run=?', (EXACT['run'],)).fetchone()
    need(row is not None, 'REVIEW')
    review = json.loads(row[0])
    need(review.get('run_digest') == pk.digest(run) and review.get('verdict') == 'PASS'
         and review.get('open_defects') == [] and review.get('proof_kinds397') == ['transport']
         and review.get('evidence', {}).get('readback') == binding
         and review['evidence'].get('native') == native, 'REVIEW')
    job = pk.read_json(root, str(Path(binding['path']).parent / 'job.json'))
    recipe = pk.read_json(root, run['recipe']['path'])
    need(pk.digest(job) == run.get('job_digest') and job.get('recipe') == recipe
         and Path(job['parent_native']).resolve() == rc.path(root, run['parent']['path']).resolve()
         and recipe.get('operation') == 'nihang_patch' and recipe.get('frame') == 330
         and recipe.get('edits') == [dict(kind='mounted_connection519', target='mounted leader',
                                        phase='inspect_rein_form532')], 'JOB')
    value = json.loads(path.read_bytes())
    need(value.get('guard_status') == 'PASS' and not value.get('known_failures')
         and value.get('source_role') == 'current536_form_regression_only'
         and value.get('frame') == 330 and value.get('artistic_acceptance') is False
         and value.get('production_parent') is False and value.get('world_contact_qualification') is False,
         'SCOPE')
    source = value.get('source', {})
    need(source.get('sha256') == EXACT['source_sha256']
         and Path(source.get('path', '')).resolve() == rc.path(root, run['parent']['path']).resolve(), 'SOURCE')
    need(value.get('raw_before') and value['raw_before'] == value.get('raw_after')
         and value.get('source_actions_unchanged') is True, 'PRESERVATION')
    def finite(x):
        return type(x) in (int, float) and math.isfinite(x)
    for name, limit in [('source_object_world_error', 1e-7),
                        ('copy_world_reconstruction_error_m', 1e-5)]:
        need(finite(value.get(name)) and 0 <= value[name] < limit, 'SCALAR')
    n, t = value.get('copy_vertex_count'), value.get('copy_triangle_count')
    need(type(n) is int and 3 <= n <= 100_000 and type(t) is int and 100 <= t <= 200_000, 'COUNTS')
    local, world, ids, triangles = [value.get(k) for k in (
        'copy_local_vertices', 'source_world_vertices', 'source_vertex_ids', 'copy_triangles')]
    origin = value.get('hand_local_surface', {}).get('origin')
    need(all(isinstance(x, list) and len(x) == n for x in [local, world, ids])
         and isinstance(triangles, list) and len(triangles) == t
         and isinstance(origin, list) and len(origin) == 3 and all(map(finite, origin)), 'GEOMETRY')
    need(all(type(i) is int and i >= 0 for i in ids) and len(set(ids)) == n, 'VERTEX_IDS')
    error = 0.0
    for a, b in zip(local, world):
        need(isinstance(a, list) and isinstance(b, list) and len(a) == len(b) == 3
             and all(map(finite, a + b)), 'VERTICES')
        error = max(error, math.dist([a[i] + origin[i] for i in range(3)], b))
    need(error < 1e-5 and error <= value['copy_world_reconstruction_error_m'] + 1e-6, 'RECONSTRUCTION')
    need(all(isinstance(tri, list) and len(tri) == 3 and
             all(type(i) is int and 0 <= i < n for i in tri) for tri in triangles), 'TRIANGLES')
    rc.binding(root, binding)  # Source cannot change while independently checking it.
    return dict(guard_status='PASS', known_failures=[], source_report=binding,
                reconstruction_error_m=error, copy_vertex_count=n, copy_triangle_count=t,
                scope='Exact registered static-form transport only; no anatomy, art or moving-contact qualification.')
