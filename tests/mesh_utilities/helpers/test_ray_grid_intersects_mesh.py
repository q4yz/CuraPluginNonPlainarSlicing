import unittest
import numpy as np
import trimesh

from mesh_utilities.helpers.ray_grid_intersects_mesh import ray_grid_intersects_mesh   # <-- import your function here

import unittest
import numpy as np
import trimesh

   # adjust import

class TestRayIntersectsMesh(unittest.TestCase):

    def setUp(self):
        # Build a simple cube mesh
        self.mesh = trimesh.creation.box(extents=(1, 1, 1))
        self.ray_origin = np.array([[0.0, 0.0, 10.0],[1.0, 0.0, 10.0],[0.0, 1.0, 10.0],[1.0, 1.0, 10.0]])
        self.ray_directions = np.array([[0, 0, -1],[0, 0, -1],[0, 0, -1],[0, 0, -1]])

    def test_matches_trimesh_grouped(self):







        my_locations, my_index_ray, _ = ray_grid_intersects_mesh(
            self.mesh,
            self.ray_origin,
            self.ray_directions
        )

        tm_locations, tm_index_ray, _ = self.mesh.ray.intersects_location(
            self.ray_origin,
            self.ray_directions
        )

        # Group by ray index and compare counts + locations
        for ray_id in np.unique(tm_index_ray):
            my_hits = my_locations[my_index_ray == ray_id]
            tm_hits = tm_locations[tm_index_ray == ray_id]

            tm_hits = tm_hits[tm_hits[:,2] == np.min(tm_hits[:,2])]



            # Check locations match (order-insensitive)
            np.testing.assert_array_almost_equal(
                np.sort(my_hits, axis=0),
                np.sort(tm_hits, axis=0)
            )

if __name__ == "__main__":
    unittest.main()