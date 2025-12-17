import unittest
import numpy as np
import trimesh
from unittest.mock import patch, MagicMock

from mesh_utilities.mesh_tools import MeshTools

class TestTransformWrappers(unittest.TestCase):
    def setUp(self):
        # Dummy Meshes
        self.plain_mesh = trimesh.creation.box(extents=(1, 1, 0.1))
        self.mesh = trimesh.creation.box(extents=(1, 1, 1))
        self.progress_mock = MagicMock()

    def test_transform_plain_slop_calls_helper(self):
        with patch("mesh_utilities.helpers.projection_on_mesh.helper_transform_plain_slop") as mock_helper, \
             patch.object(MeshTools, "normalize_p", return_value=[1.0, 1.0, 1.0, 1.0]) as mock_norm:

            MeshTools.transform_plain_slop(self.plain_mesh, self.mesh, 1.0, self.progress_mock)

            mock_norm.assert_called_once_with(1.0)
            mock_helper.assert_called_once_with(self.plain_mesh, self.mesh, self.progress_mock)

    def test_transform_smooth_surface_calls_helper(self):
        with patch("mesh_utilities.helpers.projection_on_mesh.helper_transform_plain_after_top") as mock_helper, \
             patch.object(MeshTools, "normalize_p", return_value=[2.0, 2.0, 2.0, 2.0]) as mock_norm:

            MeshTools.transform_smooth_surface(self.plain_mesh, self.mesh, 2.0, self.progress_mock)

            mock_norm.assert_called_once_with(2.0)
            mock_helper.assert_called_once_with(self.plain_mesh, self.mesh, [2.0, 2.0, 2.0, 2.0], self.progress_mock)

    def test_transform_avoid_overhangs_calls_helper(self):
        with patch("mesh_utilities.helpers.projection_on_mesh.helper_transform_plain_after_bottom") as mock_helper, \
             patch.object(MeshTools, "normalize_p", return_value=[3.0, 3.0, 3.0, 3.0]) as mock_norm:

            MeshTools.transform_avoid_overhangs(self.plain_mesh, self.mesh, 3.0, self.progress_mock)

            mock_norm.assert_called_once_with(3.0)
            mock_helper.assert_called_once_with(self.plain_mesh, self.mesh, [3.0, 3.0, 3.0, 3.0], self.progress_mock)

if __name__ == "__main__":
    unittest.main()