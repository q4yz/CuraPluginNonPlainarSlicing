import unittest

import numpy as np
import trimesh

from mesh_utilities.helpers.ray_intersects_plain_grid import ray_intersects_plain_grid


class TestRayIntersectsMesh(unittest.TestCase):

    def test_(self):
        # --- Plane erstellen: ein Quadrat in XY-Ebene bei z=0 ---
        # Vier Eckpunkte
        vertices = np.array([
            [0, 0, 0],
            [1, 0, 0],
            [1, 1, 0],
            [0, 1, 0]
        ])

        # Zwei Dreiecke für das Quadrat
        faces = np.array([
            [0, 1, 2],
            [0, 2, 3]
        ])

        plain = trimesh.Trimesh(vertices=vertices, faces=faces)

        # --- Rays definieren ---
        ray_origins = [
            (0.5, 0.5, 1.0),   # über dem Quadrat
            (0.2, 0.8, -1.0),  # unter dem Quadrat
            (2.0, 2.0, 1.0)    # außerhalb
        ]

        ray_directions = [
            (0, 0, -1),  # nach unten
            (0, 0, 1),   # nach oben
            (0, 0, -1)   # nach unten
        ]

        # --- Funktion aufrufen ---
        results, indices, face_ids = ray_intersects_plain_grid(
            plain, ray_origins
        )

        print("Intersections:", results)
        print("Indices:", list(indices))
        print("Face IDs:", face_ids)