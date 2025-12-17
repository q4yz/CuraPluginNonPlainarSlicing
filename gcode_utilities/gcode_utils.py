#from .gcode_util_interface import GcodeUtilities  GcodeUtilities
import os
import subprocess
import tempfile

import trimesh

from .helper.file_read import helper_read_gcode_file_to_dic_list
from .helper.utils import helper_get_points_from_commands
import numpy as np
from .commands import Commands
from ..mesh_utilities.helpers.projection_on_plain import distort_vertices_on_plain

class GcodeUtils:

    @staticmethod
    def read_gcode_file_to_dic_list(file_path):
        return helper_read_gcode_file_to_dic_list(file_path)

    @staticmethod
    def points_from_commands(command_list):
        return helper_get_points_from_commands(command_list)

    @staticmethod
    def offset_form_origin(commands):
        command_list = commands.command_list
        points_list = commands.get_points()
        mask = GcodeUtils.get_g1_command_points(command_list, commands.get_command_index())




        command_list_points_g1 = points_list[mask]
        bounding_box = GcodeUtils.bounding_box(command_list_points_g1)

        print("bounding" , str(bounding_box))

        min_values = bounding_box[0]
        max_values = bounding_box[1]
        center = min_values + (max_values - min_values) / 2
        offset = np.array((center[0], center[1], min_values[2]))
        return offset


    @staticmethod
    def get_g1_command_points (command_list, index_command):
        mask_g1 = np.zeros_like(index_command, dtype=bool)

        for i, index in enumerate(index_command):

            if command_list[index]["command"] == "G1":
                mask_g1[i] = True

        return mask_g1

    @staticmethod
    def bounding_box(list_points):

        min_xyz = np.nanmin(list_points[:,:3], axis=0)
        max_xyz = np.nanmax(list_points[:,:3], axis=0)
        return np.vstack((min_xyz, max_xyz))


    @staticmethod
    def segment_lines(old_commands: Commands,threshold):

        new_commands = Commands(old_commands.command_list)
        print("start - segment Lines")

        threshold_sqr = threshold ** 2
        current_xyze = np.array([])

        for i in range(old_commands.count):
            point = old_commands.getValue(i)
            index = point[0]
            xyzef = point[1]
            is_mesh = point[2]
            if np.any(np.isnan(xyzef[:4])):
                new_commands.append(idx=index , xyzef=xyzef, is_mesh=is_mesh)

            elif current_xyze.size == 0:
                current_xyze = xyzef[:4]
                new_commands.append(idx=index, xyzef=xyzef, is_mesh=is_mesh)

            else:
                end_point = np.where(np.isnan(xyzef[:4]), current_xyze, xyzef[:4])
                distance_sqr = np.sum((current_xyze[:-1] - end_point[:-1]) ** 2)

                num_segments = int(np.ceil(np.sqrt(distance_sqr) / threshold)) if distance_sqr > threshold_sqr else 2
                new_commands.extend(index, (np.linspace(current_xyze, end_point, num=num_segments)[1:]), xyzef[4], is_mesh  )

                current_xyze = end_point

        old_commands.override(new_commands)

    @staticmethod
    def transform_back_gcode_on_plain(commands, plain: trimesh.Trimesh):
        print("start - zBackTrans")


        points = commands.get_points()
        mask = ~np.any(np.isnan(points[:,:3]), axis=1)
        sub_points = points[mask,:3]

        plain.apply_scale([1, 1, -1])
        distort_vertices_on_plain(plain, sub_points)
        plain.apply_scale([1, 1, -1])

        points[mask,:3] = sub_points

        print("end - zBackTrans")

    @staticmethod
    def export(commands, path):
        GcodeUtils.export_string_list(commands.get_string_list(), path)


    @staticmethod
    def export_string_list(string_list, path):


        try:
            with open(path, 'w') as file:
                for s in string_list:
                    file.write(s + '\n')
        except Exception as e:
            print(f"Error writing to file: {e}")
        else:
            print("File written successfully.")

        print("end - printTofile")

    @staticmethod
    def mesh_to_gcode(mesh, settings):

        with tempfile.NamedTemporaryFile(suffix=".stl", delete=False) as temp_stl:
            mesh.export(temp_stl.name)  # Save mesh as STL

            slic3r_path = os.path.abspath(
                os.path.join("..", "external_tools", "Slic3r-1.3.0.64bit", "Slic3r-console.exe"))

            print(slic3r_path)

            output_path = temp_stl.name.replace(".stl", ".gcode")
            subprocess.run([
                slic3r_path,
                temp_stl.name,
                "--output", output_path,
                "--start-gcode",
                "SET_GCODE_VARIABLE MACRO=START_PRINT VARIABLE=bed_temp VALUE=50\nSET_GCODE_VARIABLE MACRO=START_PRINT VARIABLE=extruder_temp VALUE=222\nSTART_PRINT",
                "--end-gcode", "END_PRINT",
                "--first-layer-bed-temperature", "50",
                "--filament-diameter", "1.75",
                "--skirts", "0",
                "--external-perimeters-first", "1",
                "--before-layer-gcode", ";LAYER:[layer_num]",
                "--first-layer-height", " 0.2488"
            ], creationflags=subprocess.CREATE_NO_WINDOW)

            print(f"Generated G-code: {output_path}")
            return output_path



