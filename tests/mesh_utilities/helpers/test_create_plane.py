import unittest
import numpy as np
import trimesh
from mesh_utilities.helpers.create_plane import helper_create_plane

class TestHelperCreatePlane(unittest.TestCase):
    def test_plane_creation(self):
        # Bounding Box: zwei Punkte (min, max)
        boundingbox = (np.array([0.0, 0.0, 0.0]),
                       np.array([1.0, 1.0, 0.0]))
        resolution = 10.0  # 10 Punkte pro Einheit

        mesh = helper_create_plane(boundingbox, resolution)

        # 1. Typ prüfen
        self.assertIsInstance(mesh, trimesh.Trimesh)

        # 2. Vertices vorhanden
        self.assertGreater(len(mesh.vertices), 0)

        # 3. Faces vorhanden
        self.assertGreater(len(mesh.faces), 0)

        # 4. Alle Z-Koordinaten = 0
        self.assertTrue(np.allclose(mesh.vertices[:, 2], 0.0))

        # 5. Plausible Anzahl an Vertices
        # Erwartung: (x_steps * y_steps)
        v_min, v_max = boundingbox
        x_steps = int((v_max[0] - v_min[0] + 2*1.015435) * resolution)
        y_steps = int((v_max[1] - v_min[1] + 2*1.015435) * resolution)
        expected_vertices = x_steps * y_steps
        self.assertEqual(len(mesh.vertices), expected_vertices)

if __name__ == "__main__":
    unittest.main()
