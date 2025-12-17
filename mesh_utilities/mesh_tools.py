
from typing import Union, Sequence


from .helpers.splitting import helper_multi_split
from .helpers.smoothing import helper_smooth_plain_mesh
from .helpers.create_plane import helper_create_plane
from .helpers.projection_on_mesh import helper_transform_plain_after_top, helper_transform_plain_after_bottom, helper_transform_plain_slop
from .helpers.projection_on_plain import helper_distort_mesh_on_plain



import numpy as np
import trimesh



class MeshTools:

    @staticmethod
    def multi_split(
            mesh: trimesh.Trimesh,
            normal: np.ndarray,
            steps: np.ndarray,
            progress_callback=None
    ):
        if mesh is None or normal is None or steps is None:
            raise ValueError("mesh, normal, and steps must not be None")

        helper_multi_split(mesh, normal, steps, progress_callback)


    @staticmethod
    def smooth_plain_mesh(
            plain_mesh: trimesh.Trimesh,
            p: Union[int, float, Sequence[Union[int, float]], np.ndarray],
            progress_callback = None
    ):
        p_array = MeshTools.normalize_p(p)
        helper_smooth_plain_mesh(plain_mesh, p_array, progress_callback)
        pass

    @staticmethod
    def create_plane(
            bounding_box,
            resolution,
            padding = 1,
            progress_callback = None
    ) -> trimesh.Trimesh:

        return helper_create_plane(bounding_box, resolution, padding)

    @staticmethod
    def distort_mesh_on_plain(
            plain_mesh: trimesh.Trimesh,
            mesh: trimesh.Trimesh,
            progress_callback=None
    ):

        helper_distort_mesh_on_plain(plain_mesh, mesh, progress_callback)



    @staticmethod
    def transform_plain_slop(
            plain_mesh: trimesh.Trimesh,
            mesh: trimesh.Trimesh,
            p: Union[int, float, Sequence[Union[int, float]], np.ndarray],
            progress_callback=None
    ):
        p_array = MeshTools.normalize_p(p)
        helper_transform_plain_slop(plain_mesh, mesh, progress_callback)
        pass


    @staticmethod
    def transform_smooth_surface(
            plain_mesh: trimesh.Trimesh,
            mesh: trimesh.Trimesh,
            p: Union[int, float, Sequence[Union[int, float]], np.ndarray],
            progress_callback=None
    ):

        p_array = MeshTools.normalize_p(p)
        helper_transform_plain_after_top(plain_mesh, mesh, p_array, progress_callback )



    @staticmethod
    def transform_avoid_overhangs(
            plain_mesh: trimesh.Trimesh,
            mesh: trimesh.Trimesh,
            p: Union[int, float, Sequence[Union[int, float]], np.ndarray],
            progress_callback=None
    ):
        p_array = MeshTools.normalize_p(p)
        helper_transform_plain_after_bottom(plain_mesh, mesh, p_array, progress_callback)

    @staticmethod
    def shift_to_center(mesh: trimesh.Trimesh):
        mesh.apply_translation(
            -MeshTools.get_center_offset(mesh)
        )

    @staticmethod
    def shift_from_center_to_point(mesh: trimesh.Trimesh, point:np.ndarray):
        offset = - MeshTools.get_center_offset(mesh) + point
        mesh.apply_translation(
            offset )
        return offset

    @staticmethod
    def get_center_offset( mesh: trimesh.Trimesh) -> np.ndarray:
        center = mesh.bounding_box.centroid
        z_min = mesh.bounding_box.bounds[0, 2]

        return np.array([center[0], center[1], z_min])


    @staticmethod
    def split_mesh_on_edges_from_plain(
            plain_mesh: trimesh.Trimesh,
            mesh: trimesh.Trimesh,
            progress_callback=None
    ):

        x_coords = plain_mesh.vertices[:, 0]
        y_coords = plain_mesh.vertices[:, 1]

        unique_x_coords = np.unique(x_coords)
        normal = [1, 0, 0]
        # unique_x_coords = [x + 0.00001 for x in unique_x_coords]
        MeshTools.multi_split(mesh, normal, unique_x_coords, progress_callback)

        unique_y_coords = np.unique(y_coords)
        normal = [0, 1, 0]
        # unique_y_coords = [y + 0.0001 for y in unique_y_coords]
        MeshTools.multi_split(mesh, normal, unique_y_coords, progress_callback)

    @staticmethod
    def normalize_p(p: Union[int, float, Sequence[Union[int, float]], np.ndarray]) -> list[float]:
        """
        Normalisiert p:
        - wenn Zahl → [p, p, p, p]
        - wenn Sequenz oder np.ndarray mit 4 Werten → Liste mit 4 Werten
        """
        if isinstance(p, (int, float)):
            return [float(p)] * 4
        elif isinstance(p, np.ndarray):
            if p.shape[0] != 4:
                raise ValueError("np.ndarray muss genau 4 Werte enthalten")
            return p.astype(float).tolist()
        elif isinstance(p, Sequence):
            if len(p) != 4:
                raise ValueError("Sequenz muss genau 4 Werte enthalten")
            return [float(x) for x in p]
        else:
            raise TypeError("p muss Zahl, Sequenz oder np.ndarray sein")

