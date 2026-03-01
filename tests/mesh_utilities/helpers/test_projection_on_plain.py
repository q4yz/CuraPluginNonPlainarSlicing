import unittest
import numpy as np
import trimesh
from unittest.mock import patch

from mesh_utilities.helpers.projection_on_plain import distort_vertices_on_plain
import mesh_utilities.helpers.projection_on_plain as proj_mod


class TestDistortVerticesOnPlain(unittest.TestCase):


    def make_plane(self, z=0):
        vertices = np.array([
            [-1, -1, z],
            [ 1, -1, z],
            [ 1,  1, z],
            [-1,  1, z]
        ])
        faces = np.array([
            [0, 1, 2],
            [0, 2, 3]
        ])
        return trimesh.Trimesh(vertices=vertices, faces=faces)

    # --- Mock-Funktionen ---

    def mock_intersects_all(self, plain, ray_origin):
        n = len(ray_origin)
        locations = np.zeros((n, 3))
        index_ray = np.arange(n)
        return locations, index_ray, None

    def mock_intersects_partial(self, plain, ray_origin):
        locations = np.zeros((2, 3))
        index_ray = np.array([0, 1])
        return locations, index_ray, None

    def mock_intersects_none(self, plain, ray_origin):
        return np.zeros((0, 3)), np.zeros((0,), dtype=int), None

    def mock_intersects_mismatch(self, plain, ray_origin):
        locations = np.zeros((3, 3))
        index_ray = np.array([0, 1])
        return locations, index_ray, None

    # --- Tests ---

    @patch.object(proj_mod, "ray_intersects_plain_grid")
    def test_distort_all_hits(self, mock_intersects):
        mock_intersects.side_effect = self.mock_intersects_all

        plane = self.make_plane()
        vertices = np.array([[0, 0, 5], [1, 1, 5], [2, 2, 5]])

        distort_vertices_on_plain(plane, vertices)

        self.assertTrue(np.all(vertices[:, 2] == 5))

    @patch.object(proj_mod, "ray_intersects_plain_grid")
    def test_distort_partial_hits(self, mock_intersects):
        mock_intersects.side_effect = self.mock_intersects_partial

        plane = self.make_plane()
        vertices = np.array([[0, 0, 5], [1, 1, 5], [2, 2, 5]])

        distort_vertices_on_plain(plane, vertices)

        self.assertEqual(vertices[0, 2], 5)
        self.assertEqual(vertices[1, 2], 5)
        self.assertEqual(vertices[2, 2], 5)

    @patch.object(proj_mod, "ray_intersects_plain_grid")
    def test_distort_no_hits(self, mock_intersects):
        mock_intersects.side_effect = self.mock_intersects_none

        plane = self.make_plane()
        vertices = np.array([[0, 0, 5], [1, 1, 5]])

        distort_vertices_on_plain(plane, vertices)

        self.assertTrue(np.all(vertices[:, 2] == 5))

    @patch.object(proj_mod, "ray_intersects_plain_grid")
    def test_distort_mismatch(self, mock_intersects):
        mock_intersects.side_effect = self.mock_intersects_mismatch

        plane = self.make_plane()
        vertices = np.array([[0, 0, 5], [1, 1, 5], [2, 2, 5]])

        with self.assertRaises(ValueError):
            distort_vertices_on_plain(plane, vertices)

    @patch.object(proj_mod, "ray_intersects_plain_grid")
    def test_distort_no_hits(self, mock_intersects):
        # Mock: keine Intersections
        mock_intersects.return_value = (
            np.zeros((0, 3)),  # locations
            np.zeros((0,), dtype=int),  # index_ray
            None
        )

        plane = self.make_plane()
        vertices = np.array([[0, 0, 5], [1, 1, 5]], dtype=float)

        distort_vertices_on_plain(plane, vertices)

        # Erwartung: keine Änderung
        self.assertTrue(np.all(vertices[:, 2] == 5))
