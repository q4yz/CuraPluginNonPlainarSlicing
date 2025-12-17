from concurrent.futures import ThreadPoolExecutor
from typing import Optional

import trimesh
from cura.CuraApplication import CuraApplication
from UM.Logger import Logger
from UM.Scene.SceneNode import SceneNode
from UM.Scene.Iterator.DepthFirstIterator import DepthFirstIterator
import numpy as np
from trimesh import Trimesh

from cura.Settings.GlobalStack import GlobalStack

from .mesh_utilities.mesh_tools import MeshTools
from UM.Mesh.MeshData import MeshData
from cura.UI.MachineSettingsManager import MachineSettingsManager

class MyPreProcessor:
    def __init__(self, app):
        self._app: CuraApplication = app
        self._prefs = app.getPreferences()


    def read_settings(self) :
        # Beispiel: Master-Setting und Richtungs-Settings auslesen
        first_extruder : Optional[GlobalStack]= self._app.getMachineManager().activeMachine.extruderList[0]
        if first_extruder:
            return None
        phi_master = first_extruder.getProperty("phi_master","value")
        x_plus = first_extruder.getProperty("x+phi", "value")
        x_minus = first_extruder.getProperty("x-phi", "value")
        y_plus = first_extruder.getProperty("y+phi", "value")
        y_minus = first_extruder.getProperty("y-phi", "value")




        Logger.log("i", f"Settings: phi_master={phi_master}, x+={x_plus}, x-={x_minus}, y+={y_plus}, y-={y_minus}")
        return phi_master, x_plus, x_minus, y_plus, y_minus

    def get_nodes(self) ->  list[SceneNode]:
        scene = self._app.getController().getScene()
        root = scene.getRoot()
        return [node for node in DepthFirstIterator(root) if node.callDecoration("isSliceable")]


    def cut_mesh(self, mesh):
        # Hier deine Logik oder Import aus anderem Codebase
        pass

    def get_plain(self):
        pass

    def get_trimesh(self, node) -> Optional[Trimesh]:
        mesh_data = node.getMeshData()
        if not mesh_data:
            return None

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

        return trimesh.Trimesh(vertices=vertices, faces=indices)



    def preprocess(self):
        Logger.log("i", "Starting preprocessor")
        settings = self.read_settings()


        nodes = self.get_nodes()

        if nodes.__len__() == 0:
            Logger.log("i", "No Node found")
            return
        node = nodes[0]


        mesh: trimesh.Trimesh = self.get_trimesh(node)
        if not mesh:
            Logger.log("i", "No Mesh found")
            return


        plain = MeshTools.create_plane(mesh.bounds, 1 )

        MeshTools.transform_avoid_overhangs(plain, mesh, 30)

        MeshTools.split_mesh_on_edges_from_plain(plain, mesh)

        MeshTools.distort_mesh_on_plain(plain, mesh)

        self.save_trimesh_to_node(node, mesh)

        #TODO save the mash back in the node: mesh




    def save_trimesh_to_node(self, node, mesh: trimesh.Trimesh):
        if mesh is None:
            return
        md = MeshData()
        md.set(
            vertices=mesh.vertices,
            indices=mesh.faces,
            normals=None,  # optional, kannst du berechnen lassen
            colors=None,
            uvs=None,
            file_name=None,
            center_position=None,
            zero_position=None,
            attributes=None,
            mesh_id=None
        )
        node.setMeshData(md)


        return




'''  self.center_offset = MeshTools.get_center_offset(self.__mesh)
        print("center_offset", self.center_offset)
        self.move_center_to_point([0, 0, 0])

        if self.__transformation_option is not None:

            self.__transform_plain()
            self.__progress_main.initialize(7)
            MeshTools.split_mesh_on_edges_from_plain(self.__plain, self.__mesh, self.__progress_sub)
            self.__progress_main.step()

            MeshTools.distort_mesh_on_plain(self.__plain, self.__mesh, self.__progress_sub)
            self.__progress_main.step()
        else:
            self.__progress_main.step()
            self.__progress_main.step()

        gcode_path = GcodeUtils.mesh_to_gcode(self.__mesh, None)
        self.__progress_main.step()

        self.g = GcodeObject(gcode_path)
        self.g.move_to_center()
        self.__progress_main.step()

        if self.__transformation_option is not None:
            self.g.segment_lines(0.5)
            self.__progress_main.step()

            self.g.transform_back_gcode_on_plain(self.__plain)
            self.__progress_main.step()
        else:
            self.__progress_main.step()
            self.__progress_main.step()

        new_pos = self.g.get_offset_from_origin()

        self.center_offset = np.array(self.center_offset)
        new_pos = np.array(new_pos)
        shift = self.center_offset - new_pos
        shift[2] += 0.25

        self.g.offset_points(shift)

        self.__progress_main.step()

        # transformieren etc.

        with ThreadPoolExecutor(max_workers=2) as executor:
            future_cut = executor.submit(self.cut_mesh, tri)
            future_plain = executor.submit(self.get_plain, tri_copy)

            cut_result = future_cut.result()
            plain_result = future_plain.result()

        if self.__sub_part is not None:
            self.__sub_part.slice()
'''

