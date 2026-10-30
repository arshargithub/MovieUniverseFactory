"""Metre-space adaptation of the accepted207 pinned/length-constrained tail.

The fleshy native dock is kinematic. Only its longer hair has inertia/gravity.
No gallop airflow, source-unit thresholds or body/bone changes are inherited.
"""
import numpy as np


def response(core, extra_length=.58, segments=10, fps=24):
    core = np.asarray(core, dtype=float)
    if (core.ndim != 3 or core.shape[1:] != (6, 3) or len(core) < 3
            or not np.isfinite(core).all() or not .3 <= extra_length <= .8):
        raise ValueError('TAIL426_CORE')
    lengths = np.full(segments, extra_length / segments)
    direction = np.array([0., 0., -1.])
    p = core[0, -1] + np.arange(segments + 1)[:, None] * lengths[0] * direction
    velocity = np.zeros_like(p)
    rows = []
    dt = 1 / (fps * 8)
    for i in range(-48, len(core)):
        root = core[max(i, 0), -1]
        oldroot = core[max(i - 1, 0), -1]
        for sub in range(8):
            anchor = oldroot + (root - oldroot) * ((sub + 1) / 8)
            target = anchor + np.arange(segments + 1)[:, None] * lengths[0] * direction
            old = p.copy()
            # A gentle rest bias supports hair clumps, rather than a rigid rod.
            velocity += (np.array([0., 0., -9.81]) + 2.0 * (target - p) - 3.8 * velocity) * dt
            p += velocity * dt
            for _ in range(30):
                p[0] = anchor
                for j, length in enumerate(lengths):
                    delta = p[j + 1] - p[j]
                    correction = delta * (1 - length / max(np.linalg.norm(delta), 1e-12))
                    if j == 0:
                        p[j + 1] -= correction
                    else:
                        p[j] += correction * .5
                        p[j + 1] -= correction * .5
            p[0] = anchor
            velocity = (p - old) / dt
        if i >= 0:
            rows.append(np.concatenate([core[i], p[1:]], axis=0))
    result = np.asarray(rows)
    if not np.isfinite(result).all():
        raise ValueError('TAIL426_NONFINITE')
    return result


def frames(chain):
    """Stable cross sections for clumped hair; reject zero-length tangents."""
    p = np.asarray(chain, dtype=float)
    tangent = np.gradient(p, axis=0)
    tangent /= np.maximum(np.linalg.norm(tangent, axis=1)[:, None], 1e-12)
    side = np.cross(tangent, np.array([1., 0., 0.]))
    fallback = np.linalg.norm(side, axis=1) < .1
    side[fallback] = np.cross(tangent[fallback], [0., 1., 0.])
    side /= np.linalg.norm(side, axis=1)[:, None]
    return side, np.cross(tangent, side)
