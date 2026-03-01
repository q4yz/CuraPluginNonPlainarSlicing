

import os.path #To find the QML files.
from PyQt6.QtCore import pyqtProperty, pyqtSignal, Qt, QUrl, QObject, QVariant #To define a shortcut key and to find the QML files, and to expose information to QML.

from .NonPlainerObjectDecorator import NonPlainerObjectDecorator
from UM.Application import Application #To register the information dialogue.
from UM.Event import Event #To understand what events to react to.
from UM.Logger import Logger #To improve visibility into what's happening.
from UM.PluginRegistry import PluginRegistry #To find the QML files in the plug-in folder.
from UM.Scene.Selection import Selection #To get the current selection and some information about it.
from UM.Tool import Tool #The PluginObject we're going to extend.
from cura.Scene.CuraSceneNode import CuraSceneNode


class ExampleTool(Tool): #The Tool class extends from PluginObject, and we have to be a PluginObject for the plug-in to load.
    ##  Creates an instance of this tool.
    #
    #   Here you can set some additional metadata.
    def __init__(self):
        super().__init__()

        self._shortcut_key = Qt.Key.Key_X

        self.info_window = None

        Logger.log("d", f'Greetings from {__file__}')

    def event(self, event):
        super().event(event)

        if event.type == Selection.hasSelection():
            node = self._get_selected_node()
            if node:
                Logger.log("d", f"Selected node: {node.getName()}")
                self._toggle_nonplainer(node)

    ##  Creates a modal dialogue with information about the selection.
    def _createDialogue(self):
        #Create a QML component from the SelectionInfo.qml file.
        Logger.log("d", f'Attempting to create dialog')
        qml_file_path = os.path.join(PluginRegistry.getInstance().getPluginPath(self.getPluginId()), "SelectionInfo.qml")
        component = Application.getInstance().createQmlComponent(qml_file_path)

        return component

    def _get_selected_node(self):
        selected = Selection.getSelectedObject(0)
        if selected and isinstance(selected, CuraSceneNode):
            return selected
        return None

    def _toggle_nonplainer(self, node):
        if node.callDecoration("isNonPlainer"):
            # Already decorated → toggle state
            if node.callDecoration("isActivated"):
                node.callDecoration("deactivate")
            else:
                node.callDecoration("activate")
        else:
            # Not decorated → add + activate
            decorator = NonPlainerObjectDecorator(node)
            node.addDecorator(decorator)




