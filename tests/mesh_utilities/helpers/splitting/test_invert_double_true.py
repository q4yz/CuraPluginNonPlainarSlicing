import unittest
import numpy as np
from mesh_utilities.helpers.splitting import invert_double_true


class TestInvertDoubleTrue(unittest.TestCase):

    def test_single_true_case(self):
        result = invert_double_true([], [])
        expected = np.empty((0,3), dtype=bool)
        np.testing.assert_array_equal(result, expected)


    def test_single_true_case2(self):
        # Ein Face, genau ein Vertex über der Ebene
        list_intersecting_faces = [
            [0, 1, 2]
        ]
        mask_vertices_above_plain = np.array([True, False, False])

        result = invert_double_true(list_intersecting_faces, mask_vertices_above_plain)

        expected = np.array([[True, False, False]])
        np.testing.assert_array_equal(result, expected)

    def test_double_true_case(self):
        # Ein Face, zwei Vertices über der Ebene → invertieren
        list_intersecting_faces = [
            [0, 1, 2]
        ]
        mask_vertices_above_plain = np.array([True, True, False])

        result = invert_double_true(list_intersecting_faces, mask_vertices_above_plain)

        expected = np.array([[False, False, True]])
        np.testing.assert_array_equal(result, expected  )

    def test_multiple_faces(self):
        # Zwei Faces, gemischte Fälle
        list_intersecting_faces = [
            [0, 1, 2],
            [1, 2, 3],
            [0, 2, 3]
        ]
        mask_vertices_above_plain = np.array([True, False, False, True])

        result = invert_double_true(list_intersecting_faces, mask_vertices_above_plain)

        expected = np.array([
            [True, False, False],   # Face 1: genau ein True → nicht invertieren
            [False, False, True],    # Face 2: genau ein True True → nicht invertieren
            [False, True, False],
        ])

        np.testing.assert_array_equal(result, expected)
