import unittest

from mesh_utilities.helpers.splitting import *


class TestCutMeshOnZZero(unittest.TestCase):

    def test_cut_simple_tetrahedron_double_intersection(self):
        """
        Wir schneiden ein einfaches Tetraeder, bei dem genau 2 Faces die Z=0 Ebene schneiden.
        Das ist ein perfekter Minimalfall, um die Pipeline zu testen.
        """

        # Tetraeder:
        #  - Ein Punkt unter Z=0
        #  - Drei Punkte über Z=0
        vertices = np.array([
            [0.0, 0.0, -1.0],   # v0 unterhalb
            [1.0, 0.0,  1.0],   # v1 oberhalb
            [0.0, 1.0,  1.0],   # v2 oberhalb
            [-1.0, 0.0, 1.0],   # v3 oberhalb
        ])

        faces = np.array([
            [0, 1, 2],   # schneidet
            [0, 2, 3],   # schneidet
            [0, 3, 1],   # schneidet
            [1, 2, 3],   # komplett oberhalb → bleibt unverändert
        ])

        mesh = trimesh.Trimesh(vertices=vertices, faces=faces)

        result = cut_mesh_on_z_zero(mesh)

        # ------------------------------
        # 1. Ergebnis ist ein Mesh
        # ------------------------------
        self.assertIsInstance(result, trimesh.Trimesh)

        # ------------------------------
        # 2. Keine alten Vertices verändert
        # ------------------------------
        np.testing.assert_array_equal(result.vertices[:4], vertices)

        # ------------------------------
        # 3. Neue Vertices müssen auf Z=0 liegen
        # ------------------------------
        new_vertices = result.vertices[4:]
        self.assertTrue(np.allclose(new_vertices[:, 2], 0.0))

        # ------------------------------
        # 4. Faces müssen gültige Indizes enthalten
        # ------------------------------
        self.assertTrue(np.all(result.faces >= 0))
        self.assertTrue(np.all(result.faces < len(result.vertices)))

        # ------------------------------
        # 5. Mindestens ein neues Face muss existieren
        # ------------------------------
        self.assertGreater(len(result.faces), len(faces))

        # ------------------------------
        # 6. Keine degenerierten Dreiecke
        # ------------------------------
        for f in result.faces:
            a, b, c = result.vertices[f]
            area = np.linalg.norm(np.cross(b - a, c - a)) * 0.5
            self.assertGreater(area, 1e-12)

        # ------------------------------
        # 7. Keine Vertices exakt auf Z=0 im Original
        # ------------------------------
        self.assertFalse(np.any(vertices[:, 2] == 0.0))


    def test_cut_simple_tetrahedron_single_intersection(self):
        """
        Wir schneiden ein einfaches Tetraeder, bei dem genau 2 Faces die Z=0 Ebene schneiden.
        Das ist ein perfekter Minimalfall, um die Pipeline zu testen.
        """

        # Tetraeder:
        #  - Ein Punkt unter Z=0
        #  - Drei Punkte über Z=0
        vertices = np.array([
            [0.0, 0.0, -1.0],   # v0 unterhalb
            [1.0, 0.0,  0.0],   # v1 auf
            [0.0, 1.0,  1.0],   # v2 oberhalb
            [-1.0, 0.0, 1.0],   # v3 oberhalb
        ])

        faces = np.array([
            [0, 1, 2],   # schneidet
            [0, 2, 3],   # schneidet
            [0, 3, 1],   # schneidet
            [1, 2, 3],   # komplett oberhalb → bleibt unverändert
        ])

        mesh = trimesh.Trimesh(vertices=vertices, faces=faces)

        result = cut_mesh_on_z_zero(mesh)

        # ------------------------------
        # 2. Keine alten Vertices verändert
        # ------------------------------
        np.testing.assert_array_equal(result.vertices[:4], vertices)

        # ------------------------------
        # 3. Neue Vertices müssen auf Z=0 liegen
        # ------------------------------
        new_vertices = result.vertices[4:]
        self.assertTrue(np.allclose(new_vertices[:, 2], 0.0))

        # ------------------------------
        # 4. Faces müssen gültige Indizes enthalten
        # ------------------------------
        self.assertTrue(np.all(result.faces >= 0))
        self.assertTrue(np.all(result.faces < len(result.vertices)))

        # ------------------------------
        # 5. Mindestens ein neues Face muss existieren
        # ------------------------------
        self.assertGreater(len(result.faces), len(faces))

        # ------------------------------
        # 6. Keine degenerierten Dreiecke
        # ------------------------------
        for f in result.faces:
            a, b, c = result.vertices[f]
            area = np.linalg.norm(np.cross(b - a, c - a)) * 0.5
            self.assertGreater(area, 1e-12)

        # ------------------------------
        # 7. Eine Vertices exakt auf Z=0 im Original
        # ------------------------------
        self.assertTrue(np.any(vertices[:, 2] == 0.0))