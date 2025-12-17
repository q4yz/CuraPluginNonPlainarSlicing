import unittest


import numpy as np
import trimesh

from mesh_utilities.mesh_tools import MeshTools

class TestMeshTools(unittest.TestCase):

    def setUp(self):
        # Einfaches Würfel-Mesh von (-1,-1,-1) bis (1,1,1)
        self.mesh = trimesh.creation.box(extents=(2, 2, 2))

    def test_get_center_offset(self):
        offset = MeshTools.get_center_offset(self.mesh)

        self.assertTrue(np.allclose(offset, [0.0, 0.0, -1.0]))

    def test_shift_to_center(self):

        mesh_copy = self.mesh.copy()
        MeshTools.shift_to_center(mesh_copy)

        # Nach Verschiebung sollte der Mittelpunkt bei (0,0,0) liegen
        center = mesh_copy.bounding_box.centroid
        self.assertTrue(np.allclose(center, [0.0, 0.0, 1.0]))

    def test_shift_center_to_point(self):
        mesh_copy = self.mesh.copy()
        target_point = np.array([5.0, -3.0, 2.0])

        target_center = np.array([5.0, -3.0, 3.0])

        offset = MeshTools.shift_from_center_to_point(mesh_copy, target_point)

        # Prüfen, ob der Mittelpunkt jetzt am Zielpunkt liegt
        new_center = mesh_copy.bounding_box.centroid
        print(new_center)
        print(target_point)
        self.assertTrue(np.allclose(new_center, target_center))


        expected_offset = target_point - MeshTools.get_center_offset(self.mesh)
        self.assertTrue(np.allclose(offset, expected_offset))





if __name__ == "__main__":
    unittest.main()
