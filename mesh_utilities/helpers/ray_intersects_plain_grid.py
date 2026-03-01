import math

import numpy as np
import trimesh


def point_in_triangle(pt, tri):
    # Barycentric technique in 2D
    x, y = pt
    x1, y1 = tri[0]
    x2, y2 = tri[1]
    x3, y3 = tri[2]

    denom = (y2 - y3)*(x1 - x3) + (x3 - x2)*(y1 - y3)
    a = ((y2 - y3)*(x - x3) + (x3 - x2)*(y - y3)) / denom
    b = ((y3 - y1)*(x - x3) + (x1 - x3)*(y - y3)) / denom
    c = 1 - a - b
    return (-1e-5 <= a <= 1+1e-5) and (-1e-5 <= b <= 1+1e-5) and (-1e-5 <= c <= 1+1e-5)

def calculate_intersection(face, origin, vertices, check_bounds=True):
    # Extract triangle vertices

    v1, v2, v3 = vertices[face,:]
    eps = 1e-5
    ox, oy, oz = origin


    for v in (v1, v2, v3):
        if abs(v[0] - ox) < eps and abs(v[1] - oy) < eps:
            # Direct hit on a vertex in XY
            return (v[0], v[1], v[2])

    # Check XY containment
    xy_tri = [(v1[0], v1[1]), (v2[0], v2[1]), (v3[0], v3[1])]
    pt_xy = (origin[0], origin[1])
    if check_bounds and not point_in_triangle(pt_xy, xy_tri)  :
        return None

    # Plane equation from 3 points
    p1, p2, p3 = np.array(v1), np.array(v2), np.array(v3)
    normal = np.cross(p2 - p1, p3 - p1)
    a, b, c = normal
    d = -np.dot(normal, p1)

    # Ray: origin + t*(0,0,1)
    x0, y0, z0 = origin
    denom = c
    if abs(denom) < 1e-12:
        return None  # plane parallel to ray

    t = -(a*x0 + b*y0 + c*z0 + d) / denom
    z_int = z0 + t

    return (x0, y0, z_int)

def undo_matrix(point, M):
    p = np.array([point[0], point[1], point[2], 1.0])
    p_local = M @ p
    return p_local[:3]




def ray_intersects_plain_grid(plain: trimesh.Trimesh, origins, gcode_offset_matrix = np.eye(4)):
    verts = plain.vertices[:, :2]
    xs = np.unique(np.round(verts[:, 0], 6))
    ys = np.unique(np.round(verts[:, 1], 6))

    gcode_offset_matrix = np.linalg.inv(gcode_offset_matrix)

    if len(xs) < 2 or len(ys) < 2:
        raise ValueError("Mesh does not form a valid grid")

    dx = np.min(np.diff(xs))
    dy = np.min(np.diff(ys))

    x_min = np.min(xs)
    y_min = np.min(ys)

    # Konsistenz prüfen
    if not np.allclose(np.diff(xs), dx, atol=1e-4) or not np.allclose(np.diff(ys), dy, atol=1e-4):
        raise ValueError("Mesh grid spacing is inconsistent")

    lookup = {}
    for fid, face in enumerate(plain.faces):
        verts = plain.vertices[face]
        cx, cy, cz =  verts.min(axis=0)
        print(np.round((cy - y_min)/ dy,6))

        gx, gy = int(np.round((cx - x_min) / dx, 3)), int ( np.round((cy - y_min) / dy, 3))
        if (gx, gy) in lookup:
            lookup[(gx, gy)].append(fid)
        else:
            lookup[(gx, gy)] = [fid]

    results = []
    face_ids = []
    ray_ids = []

    for i, origin in enumerate(origins):
        # Only vertical rays

        center_origin = undo_matrix(origin, gcode_offset_matrix)

        ix, iy = center_origin[0], center_origin[1]
        key = int((ix - x_min) / dx), int ( (iy - y_min) / dy)
        if key not in lookup:

            results.append([origin[0], origin[1],0])
            ray_ids.append(i)
            face_ids.append(None)
            continue
        faces = lookup[key]
        hit = False

        for face in faces:
            point = calculate_intersection(plain.faces[face], center_origin, plain.vertices)
            if point is not None:
                results.append([origin[0], origin[1], point[2]])
                ray_ids.append(i)
                face_ids.append(face)
                hit = True
                break

        if not hit:
            point = calculate_intersection(plain.faces[faces[0]], center_origin, plain.vertices, False)
            results.append([origin[0], origin[1], point[2]])
            ray_ids.append(i)
            face_ids.append(faces[0])







    return np.array(results, dtype=float), np.array(ray_ids, dtype=int), np.array(face_ids)


pass