import numpy as np
import trimesh

from .ray_intersects_plain_grid import ray_intersects_plain_grid


def distort_vertices_on_plain (plain_mesh: trimesh.Trimesh, vertices, matrix = np.eye(4), progress_callback=None ):

    vertices = np.asarray(vertices, dtype=float)

    if vertices.size == 0:
        return None

    if not (vertices.ndim == 2 and vertices.shape[1] == 3) :
        raise  f"vertices must have shape (N, 3), got {vertices.shape}"

    #ray_origin = np.column_stack((vertices[:, 0], vertices[:, 1], np.full(len(vertices), vertices[:, 2])))

    locations, index_ray, _ = ray_intersects_plain_grid(plain_mesh, vertices, matrix)

    if len(locations) != len(vertices):
        raise "len(locations) != len(vertices)"



    vertices[index_ray, 2] += locations[:, 2]  # is saver but not necessary
    return None

def helper_distort_mesh_on_plain(plain_mesh: trimesh.Trimesh, mesh: trimesh.Trimesh , progress_callback=None):
    """
        Casts vertical rays from above each vertex to detect intersections with the transformer mesh.


    """


    mesh_vertices = mesh.vertices
    distort_vertices_on_plain(plain_mesh,mesh_vertices, progress_callback = progress_callback )


    return None



