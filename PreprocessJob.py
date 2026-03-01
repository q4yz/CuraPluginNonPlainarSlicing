
from __future__ import annotations

from typing import Optional

import trimesh


from UM.Logger import Logger
import numpy as np
from trimesh import Trimesh
from UM.Job import Job




from .mesh_utilities.mesh_tools import MeshTools
from UM.Mesh.MeshData import MeshData


def getTriMesh(mesh_data: MeshData) -> Optional[Trimesh]:


    vertices = mesh_data.getVertices()
    # Uranium MeshData typically uses getIndices() for faces/triangles key
    indices = mesh_data.getIndices()

    if vertices is None:
        return None

    # Convert to numpy arrays if they aren't already
    vertices = np.array(vertices)
    if indices is not None:
        indices = np.array(indices)

    # Uranium often stores vertices as a flat array [x,y,z, x,y,z, ...], reshape if valid
    if vertices.ndim == 1:
        # Ensure divisible by 3
        if len(vertices) % 3 == 0:
            vertices = vertices.reshape((-1, 3))

        else:
            Logger.log("w", "Vertex count not divisible by 3")
            return None

    if indices is not None and indices.ndim == 1:
         if len(indices) % 3 == 0:
            indices = indices.reshape((-1, 3))

    vertices = vertices[:, [0, 2, 1]]

    return trimesh.Trimesh(vertices=vertices, faces=indices)


def getMeshData(tri_mesh: trimesh.Trimesh) -> Optional[MeshData]:
    if tri_mesh is None or len(tri_mesh.vertices) == 0 or len(tri_mesh.faces) == 0:
        Logger.log("w", "Mesh is empty, cannot save to node")
        return None

    vertices = tri_mesh.vertices.astype(np.float32)
    vertices = vertices[:, [0, 2, 1]]
    indices = tri_mesh.faces.astype(np.int32).flatten()

    return MeshData(vertices=vertices, indices=indices)


class PreprocessJob(Job):
    def __init__(self, npod : "NonPlainerObjectDecorator", settings ):
        super().__init__()
        self.plain = None
        self._npod : "NonPlainerObjectDecorator" = npod
        self._settings = settings


    def run(self):


        mesh = getTriMesh(self._npod.getMesh())

        if not mesh:
            Logger.log("w", "No Mesh found")
            return



        plain = MeshTools.create_plane(mesh.bounds, 1)
        Logger.log("i", "plain generated")
        MeshTools.transform_avoid_overhangs(plain, mesh, self._settings)
        Logger.log("i", "transformed  plain")
        MeshTools.split_mesh_on_edges_from_plain(plain, mesh)
        Logger.log("i", "mesh  split")
        MeshTools.distort_mesh_on_plain(plain, mesh)
        Logger.log("i", "mesh  distorted")


        self._npod.setTransformedMesh(getMeshData(mesh))
        self._npod.setTransformationPlain(plain)

        self._npod.activate()




