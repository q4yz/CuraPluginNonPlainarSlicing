from .SelectionTool import ExampleTool
from .Settings import Settings
from .main import MyPlugin

def getMetaData():
    return {
        "name": "MyPlugin",
        "author": "Albert",
        "version": "1.0",
        "description": "Mein erstes Cura Plugin",
        "api": 8
    }

def register(app):
    extension_instance = MyPlugin(app)

    settings_instance = Settings()

    return {
        "extension": extension_instance,
        "setting_definitions_appender": settings_instance,
        "tool": ExampleTool()
    }


