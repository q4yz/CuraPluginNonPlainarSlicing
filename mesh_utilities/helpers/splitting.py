from typing import Callable, Any

import trimesh
import numpy as np






def helper_multi_split(mesh: trimesh.Trimesh,
                       normal: np.ndarray,
                       steps: np.ndarray,
                       progress_callback: Callable[[float], Any] | None = None):
    """
        Slices a 3D mesh multiple times along planes perpendicular to a given normal.

        Example:
    """

    rotation_matrix: np.ndarray = rotate_to_align(normal, target=(0, 0, 1))
    mesh.apply_transform(rotation_matrix)

    applied_offset: float = 0.0

    i = 0
    total = len(steps)

    for step in steps:
        # Translate the mesh by the step in the z direction

        if progress_callback is not None:
            progress_callback(i / total)
            i = i + 1

        step_translation = trimesh.transformations.translation_matrix([0, 0, -step - applied_offset])
        applied_offset = -step
        mesh.apply_transform(step_translation)

        # Split the faces on the z=0 plane
        temp_mesh = cut_mesh_on_z_zero(mesh)

        mesh.vertices = temp_mesh.vertices
        mesh.faces = temp_mesh.faces


    translation_vector = [0, 0, -applied_offset]
    translation_matrix = trimesh.transformations.translation_matrix(translation_vector)
    mesh.apply_transform(translation_matrix)

    inverse_rotation_matrix = np.linalg.inv(rotation_matrix)
    mesh.apply_transform(inverse_rotation_matrix)

    if progress_callback is not None:
        progress_callback(1)
    return None


def invert_double_true(list_intersecting_faces, mask_vertices_above_plain):
    mask_single_value = np.full((len(list_intersecting_faces), 3), False)
    for i, f in enumerate(list_intersecting_faces):
        if np.sum(mask_vertices_above_plain[f]) == 1:
            mask_single_value[i] = [mask_vertices_above_plain[v] for v in f]
        else:
            mask_single_value[i] = [~mask_vertices_above_plain[v] for v in f]
    return mask_single_value


def bring_true_to_front(mask_single_value, list_intersecting_faces):
    for i in range(mask_single_value.shape[0]):
        # Find the index of the first True value in the row
        true_index = np.argmax(mask_single_value[i])

        # If a True is found, rotate the row so that the True value comes to the front
        if true_index != 0:  # Only rotate if the first True is not already at the front
            mask_single_value[i] = np.roll(mask_single_value[i], -true_index)
            list_intersecting_faces[i] = np.roll(list_intersecting_faces[i], -true_index)
    return list_intersecting_faces


def cut_mesh_on_z_zero(mesh: trimesh.Trimesh) -> trimesh.Trimesh:
    """
        Cuts a 3D mesh along the Z=0 plane and reconstructs intersecting faces.

    """

    old_v: np.ndarray = mesh.vertices
    old_f: np.ndarray = mesh.faces
    old_v = np.round(np.array(old_v),6)

    #assert not check_for_z_zero(old_v), "Point on Plain"

    mask_vertices_above_plain = old_v[:, 2] >= 0
    mask_vertices_below_plain = old_v[:, 2] <= 0

    mask_faces_above = np.all(mask_vertices_above_plain[old_f], axis=1)
    mask_faces_below = np.all(mask_vertices_below_plain[old_f], axis=1)
    mask_faces_point_on_line = np.any(mask_vertices_below_plain[old_f] & mask_vertices_above_plain[old_f], axis=1)

    mask_faces_non_intersecting = np.logical_or(mask_faces_above, mask_faces_below)

    list_unchanged_faces = old_f[mask_faces_non_intersecting]
    list_single_intersecting_faces = old_f[~mask_faces_non_intersecting & mask_faces_point_on_line]
    list_double_intersecting_faces = old_f[~mask_faces_non_intersecting & ~mask_faces_point_on_line]

    # Invert rows with exactly two `True` values
    mask_single_true_value = invert_double_true(list_double_intersecting_faces, mask_vertices_above_plain)

    # Rotate each row to move the first True to the beginning
    list_double_intersecting_faces = bring_true_to_front(mask_single_true_value, list_double_intersecting_faces)


    list_new_faces = np.full((2 * len( list_single_intersecting_faces) + 3 * len(list_double_intersecting_faces), 3), 0)

    list_new_vertices = np.full((len( list_single_intersecting_faces) + 2 * len(list_double_intersecting_faces), 3), 0)
    list_new_vertices = np.vstack([old_v, list_new_vertices])



    calculate_double_intersecting_faces(list_double_intersecting_faces, list_new_vertices, list_new_faces, len(old_v), 0)

    if len(list_single_intersecting_faces) != 0:
        print(len(list_single_intersecting_faces))

    calculate_single_intersecting_faces(list_single_intersecting_faces,
                                        list_new_vertices, list_new_faces,
                                        len(old_v)  + 2 * len(list_double_intersecting_faces) ,
                                        3 * len(list_double_intersecting_faces))

    list_new_vertices = np.round(list_new_vertices, 6)
    list_new_faces = np.vstack([list_unchanged_faces, list_new_faces])
    mesh_new = trimesh.Trimesh(vertices=list_new_vertices, faces=list_new_faces)

    return mesh_new

def find_intersection_on_z_plain(v1, v2):
        denom = v2[2] - v1[2]
        if np.isclose(denom, 0.0):
            return None
        t = -v1[2] / denom

    # Calculate the intersection point v12
        if  not (0 < t  < 1):
            return None

        v12 = v1 + t * (v2 - v1)
        return v12



def calculate_double_intersecting_faces(intersecting_faces, vertices, faces, vertices_index, faces_index ):
    for i, f in enumerate(intersecting_faces):
        index_v1 = f[0]
        index_v2 = f[1]
        index_v3 = f[2]
        v1 = vertices[index_v1]
        v2 = vertices[index_v2]
        v3 = vertices[index_v3]
        index_v12 = 2 * i + vertices_index
        index_v13 = 2 * i + 1 + vertices_index

        v12 = find_intersection_on_z_plain(v1, v2)
        v13 = find_intersection_on_z_plain(v1, v3)

        vertices[index_v12] = v12
        vertices[index_v13] = v13

        faces[faces_index + i * 3] = (index_v1, index_v12, index_v13)
        faces[faces_index + i * 3 + 1] = (index_v13, index_v12, index_v2)
        faces[faces_index + i * 3 + 2] = (index_v2, index_v3, index_v13)



def calculate_single_intersecting_faces(intersecting_faces, vertices, faces, vertices_index, faces_index):

    for i, (indexV1, indexV2, indexV3) in enumerate(intersecting_faces):

        hit = False

        permutations = [
        (indexV1, indexV2, indexV3),
        (indexV3, indexV1, indexV2),
        (indexV2, indexV3, indexV1)
        ]
        for i1, i2, i3 in permutations:
            v1 = vertices[i1]
            v2 = vertices[i2]
            v = find_intersection_on_z_plain(v1, v2)
            if v is None:
                continue

            if hit:
                raise RuntimeError(f"Multiple intersections for face {i}, expected exactly one.")

            i12 = i + vertices_index
            if not np.all(vertices[i12] == 0):
                raise RuntimeError(f"Vertex slot {i12} already filled before writing.")


            vertices[i12] = v


            faces[faces_index + 2 * i] = (i1, i12, i3)
            faces[faces_index + 2 * i + 1] = (i2, i3, i12)
            hit = True

        if not hit:
            raise RuntimeError(f"No intersection found for face {i}, expected exactly one.")


def check_for_z_zero(vertices: np.ndarray) -> bool:
    """
    Check if any vertices lie on the Z=0 plane.
    """
    return np.any(vertices[:, 2] == 0)



def rotate_to_align(current:np.ndarray, target=(0, 0, 1)):
    """
    Create a rotation matrix to align the `current` vector with the `target` vector.
    """

    normal = current / np.linalg.norm(current)
    target = np.array(target) / np.linalg.norm(target)
    axis = np.cross(normal, target)
    angle = np.arccos(np.dot(normal, target))
    if np.linalg.norm(axis) < 1e-6:
        # Vektoren sind parallel oder antiparallel
        if np.dot(normal, target) > 0:
            return np.eye(4)  # parallel → keine Rotation
        else:
            # antiparallel → 180° Rotation um eine beliebige orthogonale Achse
            # z.B. eine Achse orthogonal zu normal
            ortho = np.array([1, 0, 0])
            if abs(normal[0]) > 0.9:
                ortho = np.array([0, 1, 0])
            axis = np.cross(normal, ortho)
            axis = axis / np.linalg.norm(axis)
            return trimesh.transformations.rotation_matrix(np.pi, axis)

    axis = axis / np.linalg.norm(axis)
    rotation_matrix = trimesh.transformations.rotation_matrix(angle, axis)
    return rotation_matrix
