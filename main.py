from UM.Extension import Extension
from UM.Logger import Logger
from UM.Settings.SettingDefinition import SettingDefinition
from cura.CuraApplication import CuraApplication
from UM.Backend import Backend
from .MyPreProcessor import MyPreProcessor
from test11444453 import 123







class MyPlugin(Extension):
    def __init__(self, app):
        super().__init__()
        self._app:CuraApplication  = app  # store app passed from register(app)
        


        self.addMenuItem("Preprocessing", self.scan_meshes)
        self.addMenuItem("Postprocessing", self.scan_meshes)
        self._app.getPreferences().addPreference("my_custom_category/x+phi", True)
        self._app.getPreferences().addPreference("my_custom_category/x-phi", True)
        self._app.getPreferences().addPreference("my_custom_category/y+phi", True)
        self._app.getPreferences().addPreference("my_custom_category/y-phi", True)




        #SettingRegistry.getInstance().addDefinition(my_setting)

    def scan_meshes(self):
        # Safe to access the application here (after registration, on user action)
        app = self._app or CuraApplication.getInstance()
        p = MyPreProcessor(app)
        p.preprocess()




    def on_scene_changed(self, *args, **kwargs):
        Logger.log("i", "Scene changed – running preprocessor")

