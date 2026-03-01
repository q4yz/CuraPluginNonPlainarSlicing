import numpy as np


def ray_grid_intersects_mesh(mesh, ray_origins, ray_directions, mode="min", resolution = 2):
    triangles = mesh.triangles
    scale = resolution
    ray_map = {(int(round(x * scale)), int(round(y * scale))): i
               for i, (x, y, _) in enumerate(ray_origins)}

    hits = [None] * len(ray_origins)
    for tri_index, tri in enumerate(triangles):
        xmin, xmax = tri[:, 0].min(), tri[:, 0].max()
        ymin, ymax = tri[:, 1].min(), tri[:, 1].max()

        for xs in range(int(np.floor(xmin * scale)), int(np.ceil(xmax * scale)) + 1):
            for ys in range(int(np.floor(ymin * scale)), int(np.ceil(ymax * scale)) + 1):
                if (xs, ys) not in ray_map:
                    continue
                ray_id = ray_map[(xs, ys)]
                origin = ray_origins[ray_id]
                direction = ray_directions[ray_id]

                p = intersect_ray_triangle(origin, direction, tri)
                if p is None: continue

                # keep min or max depending on mode
                if hits[ray_id] is None:
                    hits[ray_id] = (p, tri_index)
                else:
                    old_p, old_tri = hits[ray_id]
                    if mode=="min" and p[2] < old_p[2]:
                        hits[ray_id] = (p, tri_index)
                    elif mode=="max" and p[2] > old_p[2]:
                        hits[ray_id] = (p, tri_index)

    # collect results
    locs, rays, tris = [], [], []
    for ray_id, hit in enumerate(hits):
        if hit:
            p, tri_index = hit
            locs.append(p)
            rays.append(ray_id)
            tris.append(tri_index)

    return np.array(locs), np.array(rays), np.array(tris)





def intersect_ray_triangle(origin: np.ndarray, direction: np.ndarray, tri: np.ndarray):
    """
    Ray-triangle intersection using the Möller–Trumbore algorithm.
    origin: (3,) ray origin
    direction: (3,) ray direction (normalized or not)
    tri: (3,3) triangle vertices [v0, v1, v2]
    Returns intersection point (3,) or None if no hit.
    """
    v0, v1, v2 = tri
    eps = 1e-12

    # Edges of the triangle
    edge1 = v1 - v0
    edge2 = v2 - v0

    # Begin calculating determinant
    h = np.cross(direction, edge2)
    a = np.dot(edge1, h)

    if abs(a) < eps:
        return None  # Ray parallel to triangle

    f = 1.0 / a
    s = origin - v0
    u = f * np.dot(s, h)
    if u < 0.0 or u > 1.0:
        return None

    q = np.cross(s, edge1)
    v = f * np.dot(direction, q)
    if v < 0.0 or u + v > 1.0:
        return None

    # At this stage we can compute t to find out where the intersection point is on the line
    t = f * np.dot(edge2, q)
    if t < eps:
        return None  # Intersection behind origin

    # Intersection point
    return origin + direction * t