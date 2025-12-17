import unittest
import numpy as np
from mesh_utilities.helpers.splitting import calculate_double_intersecting_faces, find_intersection_on_z_plain


class TestCalculateDoubleIntersectingFaces(unittest.TestCase):

    def test_double_intersection(self):
        # Ein Face mit zwei Schnittkanten
        intersecting_faces = np.array([
            [0, 1, 2]
        ])

        # Vertices so wählen, dass:
        # v0 -> z = +1
        # v1 -> z = -1  (Schnitt auf Kante 0-1)
        # v2 -> z = -1  (Schnitt auf Kante 0-2)
        vertices = np.array([
            [0.0, 0.0, 1.0],   # v0
            [1.0, 0.0, -1.0],  # v1
            [0.0, 1.0, -1.0],  # v2
            [0.0, 0.0, 0.0],   # Platzhalter für v12
            [0.0, 0.0, 0.0]    # Platzhalter für v13
        ])

        faces = np.zeros((3, 3), dtype=int)

        vertices_index = 3   # neue Vertices beginnen ab Index 3
        faces_index = 0      # neue Faces beginnen ab Index 0

        calculate_double_intersecting_faces(
            intersecting_faces,
            vertices,
            faces,
            vertices_index,
            faces_index
        )

        # Erwartete Schnittpunkte:
        v12_expected = find_intersection_on_z_plain(vertices[0], vertices[1])
        v13_expected = find_intersection_on_z_plain(vertices[0], vertices[2])

        # Prüfen, ob die neuen Vertices korrekt gesetzt wurden
        np.testing.assert_array_almost_equal(vertices[3], v12_expected)
        np.testing.assert_array_almost_equal(vertices[4], v13_expected)

        # Erwartete Faces:
        expected_faces = np.array([
            [0, 3, 4],
            [4, 3, 1],
            [1, 2, 4]
        ])

        np.testing.assert_array_equal(faces, expected_faces)
