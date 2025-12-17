import numpy as np
import trimesh




def distort_vertices_on_plain (plain_mesh: trimesh.Trimesh, vertices, progress_callback=None ):
    ray_origin = np.column_stack((vertices[:, 0], vertices[:, 1], np.full(len(vertices), 1000)))
    ray_direction = np.full((len(vertices), 3), (0, 0, -1))
    locations, index_ray, index_tri = plain_mesh.ray.intersects_location(ray_origin, ray_direction)
    print(len(locations), ":", len(vertices))
    # assert len(locations) == len(vertices)
    # vertices[:, 2] += locations[:, 2]
    vertices[index_ray, 2] += locations[:, 2]  # is saver but not necessary
    return None

def helper_distort_mesh_on_plain(plain_mesh: trimesh.Trimesh, mesh: trimesh.Trimesh , progress_callback=None):
    """
        Casts vertical rays from above each vertex to detect intersections with the transformer mesh.


    """


    mesh_vertices = mesh.vertices
    distort_vertices_on_plain(plain_mesh,mesh_vertices, progress_callback )


    return None



