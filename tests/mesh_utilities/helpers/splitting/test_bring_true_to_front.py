import unittest
import numpy as np
from mesh_utilities.helpers.splitting import bring_true_to_front


class TestBringTrueToFront(unittest.TestCase):

    def test_empty(self):
        mask = np.array([])
        faces = np.array([[]])
        result = bring_true_to_front(mask.copy(), faces.copy())
        np.testing.assert_array_equal(result, faces)
       

    def test_true_already_front(self):
        mask = np.array([
            [True, False, False]
        ])
        faces = np.array([
            [10, 11, 12]
        ])

        result = bring_true_to_front(mask, faces)


        np.testing.assert_array_equal(result, faces)
        np.testing.assert_array_equal(mask, np.array([[True, False, False]]))

    def test_true_in_middle(self):
        mask = np.array([
            [False, True, False]
        ])
        faces = np.array([
            [10, 11, 12]
        ])

        result = bring_true_to_front(mask, faces)

        expected_mask = np.array([[True, False, False]])
        expected_faces = np.array([[11, 12, 10]])

        np.testing.assert_array_equal(mask, expected_mask)
        np.testing.assert_array_equal(result, expected_faces)

    def test_true_at_end(self):
        mask = np.array([
            [False, False, True]
        ])
        faces = np.array([
            [5, 6, 7]
        ])

        result = bring_true_to_front(mask, faces)

        expected_mask = np.array([[True, False, False]])
        expected_faces = np.array([[7, 5, 6]])

        np.testing.assert_array_equal(mask, expected_mask)
        np.testing.assert_array_equal(result, expected_faces)

    def test_multiple_rows(self):
        mask = np.array([
            [False, True, False],
            [False, False, True],
            [True, False, False]
        ])
        faces = np.array([
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ])

        result = bring_true_to_front(mask, faces)

        expected_mask = np.array([
            [True, False, False],
            [True, False, False],
            [True, False, False]
        ])

        expected_faces = np.array([
            [2, 3, 1],
            [6, 4, 5],
            [7, 8, 9]
        ])

        np.testing.assert_array_equal(mask, expected_mask)
        np.testing.assert_array_equal(result, expected_faces)