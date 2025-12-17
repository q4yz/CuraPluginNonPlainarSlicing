import unittest

import numpy as np

import trimesh
from unittest.mock import MagicMock, patch

# Angenommen deine Funktion liegt in helper.py
from mesh_utilities.helpers.splitting import helper_multi_split

class TestHelperMultiSplitBasic(unittest.TestCase):
    def test_helper_multi_split_basic(self):
        # Erstelle ein einfaches Mesh (z.B. Würfel)
        mesh = trimesh.creation.box(extents=(1, 1, 1))

        # Normalvektor für die Schnitte
        normal = np.array([0, 0, 1])

        # Schritte für die Schnitte
        steps = np.array([0.2, 0.5])

        # Mock für ProgressTracker
        progress_mock = MagicMock()

        # Mock für rotate_to_align und cut_mesh_on_z_zero
        with patch("mesh_utilities.helpers.splitting.rotate_to_align", return_value=np.eye(4)) as mock_rotate, \
             patch("mesh_utilities.helpers.splitting.cut_mesh_on_z_zero", return_value=mesh.copy()) as mock_cut:

            result = helper_multi_split(mesh.copy(), normal, steps, progress_mock)

            # Prüfen, dass rotate_to_align aufgerufen wurde
            mock_rotate.assert_called_once_with(normal, target=(0, 0, 1))

            progress_mock.assert_any_call(1.0)

            # Prüfen, dass cut_mesh_on_z_zero für jeden Schritt aufgerufen wurde
            assert mock_cut.call_count == len(steps)

            mock_rotate.assert_called()
            mock_cut.assert_called()







