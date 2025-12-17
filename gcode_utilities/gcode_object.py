

from .gcode_utils import GcodeUtils
from .commands import Commands
import numpy as np

class GcodeObject:
    commands = None
    offset = [0,0,0]

    def __init__ (self, file_path):

        command_list =  GcodeUtils.read_gcode_file_to_dic_list(file_path)
        self.commands = GcodeUtils.points_from_commands(command_list)
        self.commands.fill_nan_values()


    def move_to_center(self):
        self.offset = self.get_offset_from_origin()
        print(self.offset)
        print("offset")
        self.commands.offset_points(-self.offset)
        pass

    def move_to_original_position(self):
        self.offset_points(self.offset)


    def get_offset_from_origin(self):
        return GcodeUtils.offset_form_origin(self.commands)

    def offset_points(self, offset):
        self.commands.offset_points(offset)



    def segment_lines(self, threshold):
        GcodeUtils.segment_lines(self.commands, threshold)



    def transform_back_gcode_on_plain(self, plain):
        GcodeUtils.transform_back_gcode_on_plain(self.commands,  plain)
        pass



    def export(self, path, commands = None):
        if commands is None:
            GcodeUtils.export(self.commands, path)
        else:
            GcodeUtils.export(commands, path)





"""

    def command_list_index_of_points, command_list_points = segment_lines(command_list_index_of_points, command_list_points, l)

    def command_list_points = self.z_back_trans(command_list_points, meshobject)

        z_min = np.nanmin(command_list_points[:, 2])
        print("z min:" + str(z_min))
        offset[2] =  -z_min +0.35






    def export(self, path):
    
    z_min = np.nanmin(command_list_points[:, 2])
        print("z min:" + str(z_min))
        offset[2] =  -z_min +0.35


"""