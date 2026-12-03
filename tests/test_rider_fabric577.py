import numpy as np

from movie_factory.adapters.blender.rider_fabric577 import Cloth


def test_stretched_interior_relaxes_without_moving_the_sewn_boundary():
    side = 7
    rest = np.array([(x * .01, y * .01, 0.) for y in range(side) for x in range(side)])
    faces = [(i, i+1, i+side+1, i+side)
             for i in range(side*side-side) if i%side < side-1]
    cloth = Cloth(rest, faces)
    distorted = rest.copy()
    distorted[side*3+3, 2] = .030
    fitted = cloth.solve(distorted)
    a, b = cloth.edges.T

    def peak_stretch(points):
        return np.max(np.linalg.norm(points[a]-points[b], axis=1)
                      / np.linalg.norm(rest[a]-rest[b], axis=1))

    assert peak_stretch(distorted) > 3
    assert peak_stretch(fitted) < 1.1
    np.testing.assert_array_equal(fitted[cloth.pins], distorted[cloth.pins])
    displacement = cloth.interpolate(fitted-distorted)
    np.testing.assert_array_equal(displacement[:len(rest)], fitted-distorted)
