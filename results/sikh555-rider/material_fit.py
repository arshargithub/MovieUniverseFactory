"""Fit a cloth endpoint while holding its attachment and original yarn lengths."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve


def edges(shape):
    grid = np.arange(np.prod(shape)).reshape(shape)
    pairs = [(grid[:-1], grid[1:]), (grid[:, :-1], grid[:, 1:]),
             (grid[:-1, :-1], grid[1:, 1:]), (grid[:-1, 1:], grid[1:, :-1])]
    a, b = (np.concatenate([p[k].ravel() for p in pairs]) for k in (0, 1))
    return a, b, pairs[0][0].size + pairs[1][0].size


def cloth_metric(rest, posed):
    a, b, yarn = edges(rest.shape[:2])
    def lengths(x):
        v = x.reshape(-1, 3)
        return np.linalg.norm(v[b] - v[a], axis=1)
    def areas(x):
        v, w = x[1:, 1:] - x[:-1, :-1], x[1:, :-1] - x[:-1, :-1]
        u = x[:-1, 1:] - x[:-1, :-1]
        return .5 * (np.linalg.norm(np.cross(w, v), axis=2) +
                     np.linalg.norm(np.cross(v, u), axis=2))
    ratio = lengths(posed) / lengths(rest)
    area = areas(posed) / areas(rest)
    return dict(yarn_edges=yarn, yarn_ratio=[float(ratio[:yarn].min()), float(ratio[:yarn].max())],
                diagonal_ratio_percentiles=np.quantile(ratio[yarn:], [0, .01, .5, .99, 1]).tolist(),
                cell_area_percentiles=np.quantile(area, [0, .01, .5, .99, 1]).tolist(),
                area_ratio=float(areas(posed).sum() / areas(rest).sum()))


def fit(rest, guide, pins, collision, stages, initial=None):
    shape = rest.shape
    a, b, yarn = edges(shape[:2])
    p = rest.reshape(-1, 3)
    target = guide.reshape(-1, 3)
    q = target.copy() if initial is None else initial.reshape(-1, 3).copy()
    length = np.linalg.norm(p[b] - p[a], axis=1)
    if min(length) < 1e-6:
        raise ValueError('Material has a collapsed edge')
    free = np.broadcast_to(~pins.reshape(-1, 1), q.shape).ravel()
    q[pins.ravel()] = target[pins.ravel()]
    indices = np.column_stack((a[:, None] * 3 + np.arange(3), b[:, None] * 3 + np.arange(3)))
    rows = np.repeat(np.arange(len(a)), 6)
    for iterations, shear, anchor, damping in stages:
        weights = np.ones(len(a))
        weights[yarn:] = shear
        def cost(pos):
            measure = (np.linalg.norm(pos[b] - pos[a], axis=1) / length - 1) * weights
            obs, gap = collision(pos)
            return measure @ measure + gap @ gap + anchor * np.square(pos - target).sum()
        for step in range(iterations):
            delta = q[b] - q[a]
            size = np.maximum(1e-12, np.linalg.norm(delta, axis=1))
            error = (size / length - 1) * weights
            u = delta * (weights / (length * size))[:, None]
            j = sparse.coo_matrix((np.column_stack((-u, u)).ravel(), (rows, indices.ravel())),
                                  shape=(len(a), q.size)).tocsr()
            obs, gap = collision(q)
            system = sparse.vstack((j, obs)).tocsc()[:, free]
            rhs = np.r_[-error, gap]
            jj = system.T @ system + (anchor + damping) * sparse.eye(free.sum(), format='csc')
            dx = np.zeros(q.size)
            dx[free] = spsolve(jj, system.T @ rhs + anchor * (target - q).ravel()[free])
            dx = dx.reshape(-1, 3)
            dx *= min(1., .08 / max(1e-12, np.max(np.abs(dx))))
            old = error @ error + gap @ gap + anchor * np.square(q - target).sum()
            for scale in (1., .5, .25, .125, .0625, .03125, .015625):
                trial = q + scale * dx
                if cost(trial) <= old + 1e-13:
                    q = trial
                    break
            else:
                break
            if np.max(np.abs(scale * dx)) < 1e-6:
                break
        ratio = np.linalg.norm(q[b] - q[a], axis=1) / length
        print('Warp and weft', np.round([min(ratio[:yarn]), max(ratio[:yarn])], 5),
              'shear diagonals', np.quantile(ratio[yarn:], [.01, .99]).round(3), flush=True)
    return q.reshape(shape)
