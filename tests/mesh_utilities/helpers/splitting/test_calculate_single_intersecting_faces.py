import unittest
import numpy as np
from mesh_utilities.helpers.splitting import calculate_single_intersecting_faces, find_intersection_on_z_plain


class TestCalculateSingleIntersectingFaces(unittest.TestCase):

    def test_single_intersection(self):
        # Ein Face mit genau einer Schnittkante
        intersecting_faces = np.array([
            [0, 1, 2]
        ])

        # v0 -> z = +1
        # v1 -> z = -1  (Schnitt auf Kante 0-1)
        # v2 -> z = +1  (kein Schnitt)
        vertices = np.array([
            [0.0, 0.0, 1.0],   # v0
            [1.0, 0.0, -1.0],  # v1
            [0.0, 1.0, 0.0],   # v2
            [0.0, 0.0, 0.0]    # Platzhalter für neuen Vertex
        ])

        faces = np.zeros((2, 3), dtype=int)

        vertices_index = 3
        faces_index = 0

        calculate_single_intersecting_faces(
            intersecting_faces,
            vertices,
            faces,
            vertices_index,
            faces_index
        )

        # Erwarteter Schnittpunkt
        expected_v12 = find_intersection_on_z_plain(vertices[0], vertices[1])

        # Prüfen, ob der neue Vertex korrekt gesetzt wurde
        np.testing.assert_array_almost_equal(vertices[3], expected_v12)

        # Erwartete Faces
        expected_faces = np.array([
            [0, 3, 2],
            [0, 2, 3]
        ])

        np.testing.assert_array_equal(faces, expected_faces)

    def test_no_intersection_raises(self):
        intersecting_faces = np.array([[0, 1, 2]])
        vertices = np.array([
            [0, 0, 1],
            [1, 0, 1],
            [0, 1, 1],
            [0, 0, 0]
        ])
        faces = np.zeros((2, 3), dtype=int)

        with self.assertRaises(RuntimeError):
            calculate_single_intersecting_faces(intersecting_faces, vertices, faces, 3, 0)

    def test_multiple_intersections_raises(self):
        intersecting_faces = np.array([[0, 1, 2]])
        vertices = np.array([
            [0, 0, 1],
            [1, 0, -1],
            [0, 1, -1],
            [0, 0, 0]
        ])
        faces = np.zeros((2, 3), dtype=int)

        with self.assertRaises(RuntimeError):
            calculate_single_intersecting_faces(intersecting_faces, vertices, faces, 3, 0)

    def test_slot_already_filled_raises(self):
        intersecting_faces = np.array([[0, 1, 2]])
        vertices = np.array([
            [0, 0, 1],
            [1, 0, -1],
            [0, 1, 1],
            [9, 9, 9]   # Slot NICHT leer
        ])
        faces = np.zeros((2, 3), dtype=int)

        with self.assertRaises(RuntimeError):
            calculate_single_intersecting_faces(intersecting_faces, vertices, faces, 3, 0)
