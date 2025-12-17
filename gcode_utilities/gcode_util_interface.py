from abc import ABC, abstractmethod
import trimesh
import numpy as np




class GcodeUtilities(ABC):

    @staticmethod
    @abstractmethod
    def read_gcode_file_to_dic_list(file_path):
        pass

    @staticmethod
    @abstractmethod
    def get_points_from_commands(command_list):
        pass


