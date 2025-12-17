from .MyPluginSettings import MyPluginSettings
from .main import MyPlugin
from UM.Logger import Logger


Logger.log("i", "MyPlugin __init__.py loaded")



# Cura erwartet, dass hier ein Plugin‑Objekt zurückgegeben wird
def getMetaData():
    return {
        "name": "MyPlugin",
        "author": "Albert",
        "version": "1.0",
        "description": "Mein erstes Cura Plugin",
        "api": 8
    }

def register(app):
    # Extension-Instanz erzeugen
    extension_instance = MyPlugin(app)

    # Settings-Appender-Instanz erzeugen
    settings_instance = MyPluginSettings()

    # Beide zurückgeben
    return {
        "extension": extension_instance,
        "setting_definitions_appender": settings_instance
    }


