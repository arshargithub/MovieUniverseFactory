import numpy as np

from movie_factory.adapters.blender.sikh_crowd_stride_clearance import sole_lift


def test_toe_and_heel_lift_survive_the_horizontal_plant_boundary():
    count = 240
    idx = np.arange(count)
    poses = {"root": np.zeros((count, 3))}
    for side, start, finish in [("l", 24, 127), ("r", 139, 222)]:
        phase = np.clip((idx - start) / (finish - start), 0, 1)
        for marker, height in [("foot", .12), ("toes", .08)]:
            xyz = np.zeros((count, 3))
            xyz[:, 2] = .3 + np.sin(np.pi * phase) ** 2 * height
            poses[side + marker] = xyz
    take = {"poses": poses, "contacts": {"lfoot": (45, 102), "rfoot": (155, 205)}}
    lifts = np.array([[sole_lift(take, s, t) for s in ("l", "r")]
                      for t in np.linspace(0, 1, count)])
    assert lifts[45, 0] > .01
    assert lifts[102, 0] > .02
    assert lifts[205, 1] > .01
    assert np.all(lifts.max(axis=0) > .065)
    assert not np.any((lifts > .001).all(axis=1))
    assert np.all(lifts[[0, -1]] == 0)
