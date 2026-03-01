from UM.Extension import Extension
from UM.Logger import Logger
from UM.Scene.Iterator.DepthFirstIterator import DepthFirstIterator
from UM.Scene.SceneNode import SceneNode
from UM.Application import Application

from cura.CuraApplication import CuraApplication
from cura.Scene.CuraSceneNode import CuraSceneNode

from .NonPlainerObjectDecorator import NonPlainerObjectDecorator

from .Postprocess import Postprocess







class MyPlugin(Extension):
    def __init__(self, app):
        super().__init__()
        self._app:CuraApplication  = app  # store app passed from register(app)


        self.addMenuItem("Slice all NonPlainer", self.selectAll)
        self.addMenuItem("Slice all Normal", self.unselectAll)
        #self.addMenuItem("Postprocessing", self.scan_meshes)
        #self._app.getPreferences().addPreference("my_custom_category/x+phi", True)
        #self._app.getPreferences().addPreference("my_custom_category/x-phi", True)
        #self._app.getPreferences().addPreference("my_custom_category/y+phi", True)
        #self._app.getPreferences().addPreference("my_custom_category/y-phi", True)

        Application.getInstance().getOutputDeviceManager().writeStarted.connect(self.postprocess)



    def postprocess(self, gcode):

        Logger.log("i", "start Postprocess ###############")
        p = Postprocess()
        p.run(gcode)

        #SettingRegistry.getInstance().addDefinition(my_setting)
    def get_nodes(self) ->  list[CuraSceneNode]:
        scene = self._app.getController().getScene()
        root = scene.getRoot()
        return [
            node for node in DepthFirstIterator(root)
            if isinstance(node, CuraSceneNode) and node.callDecoration("isSliceable")
        ]

    def selectAll(self):

        nodes = self.get_nodes()

        if nodes.__len__() == 0:
            Logger.log("w", "No Node found")
            return

        for node in nodes:
            if( node.callDecoration("isNonPlainer")):
                node.callDecoration("activate")
            else:
                decorator = NonPlainerObjectDecorator(node)
                node.addDecorator(decorator)

    def unselectAll(self):

        nodes = self.get_nodes()

        if nodes.__len__() == 0:
            Logger.log("w", "No Node found")
            return

        for node in nodes:
            if (node.callDecoration("isNonPlainer")):
                node.callDecoration("deactivate")
            else:
                decorator = NonPlainerObjectDecorator(node)
                node.addDecorator(decorator)







