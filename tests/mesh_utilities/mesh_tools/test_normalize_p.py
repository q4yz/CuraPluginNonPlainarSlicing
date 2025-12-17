import unittest
import numpy as np
from mesh_utilities.mesh_tools import MeshTools

class TestNormalizeP(unittest.TestCase):

    def test_single_int(self):
        result = MeshTools.normalize_p(5)
        self.assertEqual(result, [5, 5, 5, 5])

    def test_single_float(self):
        result = MeshTools.normalize_p(3.14)
        self.assertEqual(result, [3.14, 3.14, 3.14, 3.14])

    def test_valid_sequence(self):
        seq = [1, 2, 3, 4]
        result = MeshTools.normalize_p(seq)
        self.assertEqual(result, seq)

    def test_numpy_array(self):
        arr = np.array([10, 20, 30, 40])
        result = MeshTools.normalize_p(arr)
        self.assertEqual(result, [10, 20, 30, 40])

    def test_invalid_length_sequence(self):
        with self.assertRaises(ValueError):
            MeshTools.normalize_p([1, 2, 3])  # nur 3 Werte

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            MeshTools.normalize_p({"a": 1, "b": 2})  # dict ist kein erlaubter Typ

if __name__ == "__main__":
    unittest.main()
