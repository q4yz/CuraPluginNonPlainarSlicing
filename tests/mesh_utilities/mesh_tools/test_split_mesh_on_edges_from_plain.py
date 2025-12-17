import unittest
import numpy as np
import trimesh
from unittest.mock import patch, MagicMock

from mesh_utilities.mesh_tools import MeshTools

class TestSplitMeshOnEdgesFromPlain(unittest.TestCase):
    def setUp(self):
        # Einfaches Quadrat-Mesh im XY
        self.plain_mesh = trimesh.creation.box(extents=(2, 2, 0.1))
        self.mesh = trimesh.creation.box(extents=(2, 2, 2))

    def test_calls_multi_split_twice(self):
        progress_mock = MagicMock()

        with patch("mesh_utilities.mesh_tools.MeshTools.multi_split") as mock_multi_split:
            MeshTools.split_mesh_on_edges_from_plain(self.plain_mesh, self.mesh, progress_mock)

            # Prüfen, dass genau 2 Aufrufe erfolgt sind
            self.assertEqual(mock_multi_split.call_count, 2)

            # Erster Aufruf: normal = [1,0,0]
            args_first = mock_multi_split.call_args_list[0][0]
            self.assertEqual(args_first[1], [1, 0, 0])

            # Zweiter Aufruf: normal = [0,1,0]
            args_second = mock_multi_split.call_args_list[1][0]
            self.assertEqual(args_second[1], [0, 1, 0])

            # Prüfen, dass progress_callback durchgereicht wurde
            self.assertIs(args_first[3], progress_mock)
            self.assertIs(args_second[3], progress_mock)

if __name__ == "__main__":
    unittest.main()