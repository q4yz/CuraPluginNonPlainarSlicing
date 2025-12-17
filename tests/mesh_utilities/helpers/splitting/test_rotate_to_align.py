import unittest
import numpy as np
from  mesh_utilities.helpers.splitting import rotate_to_align


class TestRotateToAlign(unittest.TestCase):

    def test_already_aligned(self):
        current = np.array([0, 0, 1])
        R = rotate_to_align(current)

        # Identity expected
        np.testing.assert_array_almost_equal(R, np.eye(4))

    def test_opposite_direction(self):
        current = np.array([0, 0, -1])
        R = rotate_to_align(current)

        # Apply rotation to current
        v_rot = (R @ np.array([0, 0, -1, 1]))[:3]

        # Should now point to +Z
        np.testing.assert_array_almost_equal(v_rot, np.array([0, 0, 1]), decimal=6)

    def test_orthogonal_vector(self):
        current = np.array([1, 0, 0])
        R = rotate_to_align(current)

        # Apply rotation
        v_rot = (R @ np.array([1, 0, 0, 1]))[:3]

        # Should now point to +Z
        np.testing.assert_array_almost_equal(v_rot, np.array([0, 0, 1]), decimal=6)

    def test_general_vector(self):
        current = np.array([1, 1, 1])
        R = rotate_to_align(current)

        v_rot = (R @ np.append(current, 1))[:3]
        v_rot /= np.linalg.norm(v_rot)

        # Should align with +Z
        np.testing.assert_array_almost_equal(v_rot, np.array([0, 0, 1]), decimal=6)

    def test_custom_target(self):
        current = np.array([0, 0, 1])
        target = np.array([1, 0, 0])

        R = rotate_to_align(current, target)
        v_rot = (R @ np.array([0, 0, 1, 1]))[:3]

        # Should align with +X
        np.testing.assert_array_almost_equal(v_rot, np.array([1, 0, 0]), decimal=6)

    def test_custom_target2(self):
        current = np.array([0, 0, 1])
        target = np.array([10, 10, 0])

        R = rotate_to_align(current, target)
        v_rot = (R @ np.array([0, 0, 1, 1]))[:3]

        # Should align with +X
        np.testing.assert_array_almost_equal(v_rot, np.array([0.707106, 0.707106, 0]), decimal=6)

        current = np.array([0, 1, 0])

        R = rotate_to_align(current, target)
        v_rot = (R @ np.array([0, 1, 0, 1]))[:3]

        np.testing.assert_array_almost_equal(v_rot, np.array([0.707106, 0.707106, 0]), decimal=6)

        current = np.array([1, 0, 0])

        R = rotate_to_align(current, target)
        v_rot = (R @ np.array([1, 0, 0, 1]))[:3]

        np.testing.assert_array_almost_equal(v_rot, np.array([0.707106, 0.707106, 0]), decimal=6)