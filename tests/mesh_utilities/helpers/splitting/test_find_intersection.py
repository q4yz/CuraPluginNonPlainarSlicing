import unittest
import numpy as np
from  mesh_utilities.helpers.splitting import find_intersection_on_z_plain

class TestIntersection(unittest.TestCase):

    def test_intersection_exists(self):
        v1 = np.array([0, 0, 1])
        v2 = np.array([0, 0, -1])

        result = find_intersection_on_z_plain(v1, v2)

        self.assertIsNotNone(result)
        self.assertAlmostEqual(result[2], 0.0)


    def test_no_intersection_exists(self):
        v1 = np.array([0, 0, 1])
        v2 = np.array([0, 0, 2])  # beide über Z=0

        result = find_intersection_on_z_plain(v1, v2)

        self.assertIsNone(result)

    def test_intersection(self):
        v1 = np.array([0.33, 0, 1])
        v2 = np.array([0, 70, -0.5])  # schneidet nicht zwischen 0 und 1

        result = find_intersection_on_z_plain(v1, v2)

        self.assertAlmostEqual(result[2], 0.0)
        self.assertGreater(result[0], min(v1[0], v2[0]))
        self.assertGreater(result[1], min(v1[1], v2[1]) )

        self.assertGreater(max(v1[0], v2[0]),result[0])
        self.assertGreater(max(v1[1], v2[1]),result[1])


