
from typing import Optional

import numpy as np
import trimesh

from UM.Extension import Extension
from cura.CuraApplication import CuraApplication
from UM.Logger import Logger
from UM.Scene.SceneNode import SceneNode
from UM.Scene.Iterator.DepthFirstIterator import DepthFirstIterator
from UM.Application import Application
from cura.Scene.CuraSceneNode import CuraSceneNode

from .gcode_utilities.gcode_object import GcodeObject





class Postprocess():
    def __init__(self):
        super().__init__()

    def get_nodes(self) ->  list[CuraSceneNode]:
        scene = CuraApplication.getInstance().getController().getScene()
        root = scene.getRoot()
        return [
            node for node in DepthFirstIterator(root)
            if isinstance(node, CuraSceneNode) and node.callDecoration("isSliceable") and node.callDecoration("isActivated")]

    def build_world_matrix(self, r):
        M = np.eye(4)

        # Extract Cura rotation
        R = r[:3, :3]

        # Reorder rows X, Z, Y → X, Y, Z
        R_reordered = R[[0, 2, 1], :]

        # Reorder columns X, Z, Y → X, Y, Z
        R_reordered = R_reordered[:, [0, 2, 1]]

        # Apply sign flip to the Y axis (row 1)
        R_reordered[1, :] *= -1

        M[:3, :3] = R_reordered

        # Translation with same sign flip
        M[:3, 3] = [r[0, 3], -r[2, 3], 0.0]

        return M

    def build_offset_matrix(self, w, l):
        T = np.eye(4)
        T[:3, 3] = [w / 2, l / 2, 0]
        return T

    def run(self ,output_device):

        Logger.log("i", "start Postprocess ###############")

        scene = CuraApplication.getInstance().getController().getScene()
        root = scene.getRoot()
        nodes: list[CuraSceneNode] = self.get_nodes()

        if nodes.__len__() == 0:
            Logger.log("w", "No Node found")
            return

        Logger.log("i", "execute")

        scene = Application.getInstance().getController().getScene()
        # If the scene does not have a gcode, do nothing
        if not hasattr(scene, "gcode_dict"):
            return
        gcode_dict = getattr(scene, "gcode_dict")
        if not gcode_dict:
            Logger.log("w", " gcode_dict Null")
            return

        # get gcode list for the active build plate
        active_build_plate_id = CuraApplication.getInstance().getMultiBuildPlateModel().activeBuildPlate
        gcode_list = gcode_dict[active_build_plate_id]
        if not gcode_list:
            Logger.log("w", "gcode_list Null")
            return

        if gcode_list.__len__() == 0:
            Logger.log("w", "gcode_list empty")
            return



        new_list = []

        for entry in gcode_list:
            # splitlines() entfernt das \n NICHT, deshalb keepends=True
            lines = entry.splitlines(keepends=False)
            new_list.extend(lines)

        gcode_list = new_list

        for i, line in enumerate(gcode_list[:10]):
            Logger.log("i", f"{i}: {line}")

        g: GcodeObject = GcodeObject(gcode_list)
        Logger.log("i", "segment_lines")
        g.segment_lines(1)
        Logger.log("i", "transform_back_gcode_on_plain")

        for node in nodes:
            if node.callDecoration("isActivated"):
                plain : trimesh.Trimesh= node.callDecoration("getTransformationPlain")
                Logger.log("i", f" start plain = {plain.bounds}")

                t = node.getWorldTransformation().getTranslation().getData()


                Logger.log("i", f" T = {t}")


                w = CuraApplication.getInstance().getMachineManager().activeMachine.getProperty("machine_width", "value")
                l = CuraApplication.getInstance().getMachineManager().activeMachine.getProperty("machine_depth", "value")


                Logger.log("i", f"w = {w}")
                Logger.log("i", f"l = {l}")

                r = node.getWorldTransformation().getData()

                M_world = self.build_world_matrix(r)
                T_offset = self.build_offset_matrix(w, l)

                M_final = T_offset @ M_world
                Logger.log("i", f"M_final = {M_final}")

                bounds = plain.bounds

                Logger.log("i", f"plain bounds = {bounds}")

                g.transform_back_gcode_on_plain(plain, M_final)

        command_list = [line + "\n" for line in g.toList()]


        gcode_dict[active_build_plate_id] = command_list
        setattr(scene, "gcode_dict", gcode_dict)















