import numpy as np

from UM.Application import Application
from UM.Logger import Logger
from UM.Mesh.MeshData import MeshData
from UM.Settings.Interfaces import DefinitionContainerInterface
from UM.Settings.SettingInstance import SettingInstance
from cura.CuraApplication import CuraApplication
from cura.Scene.CuraSceneNode import CuraSceneNode
from cura.Settings.SettingOverrideDecorator import SettingOverrideDecorator
from .PreprocessJob import PreprocessJob
from UM.Scene.SceneNode import SceneNode
from UM.Scene.SceneNodeDecorator import SceneNodeDecorator

class NonPlainerObjectDecorator(SceneNodeDecorator):

    def __init__(self, sceneNode: CuraSceneNode):
        super().__init__(sceneNode)
        self._transformation_plain = None
        self._input_mesh : MeshData = sceneNode.getMeshData()
        self._transformed_mesh  : MeshData | None = None
        self._activate = True
        self._is_initialized = False
        self._matrix = None
        self.initialize()

    def initialize(self):
        self._matrix = self.getNode().getWorldTransformation().copy()
        if self._transformed_mesh is None:
            job = PreprocessJob(self, self.read_settings())
            job.start()
        self._is_initialized = True

    def getPlainMatrix(self):
        return self._matrix


    def isInitialized(self):
        return self._is_initialized

    def isNonPlainer(self) -> bool:
        return True

    def isActivated(self) -> bool:
        return self._activate

    def getTransformationPlain(self):
        return self._transformation_plain

    def setTransformationPlain(self, value):
        self._transformation_plain = value

    def setTransformedMesh(self, mesh: MeshData):
        self._transformed_mesh = mesh

    def getTransformedMesh(self)-> MeshData:
        return self._transformed_mesh

    def getMesh(self)-> MeshData:
        return self.getNode().getMeshData()

    def activate(self):
        self.getNode().setMeshData(self._transformed_mesh)
        self._activate = True
        Application.getInstance().callLater(self.disableSupport)

    def deactivate(self):
        self.getNode().setMeshData(self._input_mesh)
        self._activate = False

    def disableSupport(self):
        node = self.getNode()
        stack = None

        if not node:
            return

        if node:
            stack = node.callDecoration("getStack")

        if not stack:
            node.addDecorator(SettingOverrideDecorator())
            stack = node.callDecoration("getStack")

        definition = stack.getSettingDefinition("support_enable")

        settings = stack.getTop()

        new_instance = SettingInstance(definition, settings)
        new_instance.setProperty("value", False)

        new_instance.resetState()
        settings.addInstance(new_instance)

    def UndoSupportSetting(self):
        decorator = self.getNode().getDecorator(SettingOverrideDecorator)
        if decorator is None:
            return
        return

    def read_settings(self):
        # Beispiel: Master-Setting und Richtungs-Settings auslesen
        active_machine = CuraApplication.getInstance().getMachineManager().activeMachine
        if not active_machine:
            return None

        # Fix: extruderList is also a method according to type checker
        extruders = active_machine.extruderList
        if not extruders:
            return None

        first_extruder = extruders[0]
        phi_master = first_extruder.getProperty("phi_master", "value")


        #Logger.log("i", f"Settings: phi_master={phi_master}, x+={x_plus}, x-={x_minus}, y+={y_plus}, y-={y_minus}")
        return np.array([ phi_master, phi_master, phi_master, phi_master])





