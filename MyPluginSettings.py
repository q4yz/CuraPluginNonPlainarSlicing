# MyPluginSettings.py
from UM.Settings.AdditionalSettingDefinitionsAppender import AdditionalSettingDefinitionsAppender


from UM.i18n import i18nCatalog

catalog = i18nCatalog("my_custom_settings")

class MyPluginSettings(AdditionalSettingDefinitionsAppender):
    def __init__(self):
        super().__init__(catalog)
        self.setPluginId("MyPluginThatAddsSettings")
        self.setVersion("1.0.0")

    def getAdditionalSettingDefinitions(self):
        return {
            "experimental": {  # This creates a new settings category
                "label": "My Custom Settings",
                "children": {
                    "phi_master": {
                        "label": "Master φ",
                        "description": "Global phi value applied to all directions",
                        "type": "int",
                        "default_value": 0,
                        "enabled": True,

                    },

                    "x+phi": {  # Make sure this name is unique!
                        "label": "+x φ",
                        "description": "This setting is generated dynamically",
                        "type": "int",
                        "default_value": 0,
                        "enabled": True,
                        "value": "phi_master"
                    },
                    "x-phi": {  # Make sure this name is unique!
                        "label": "-x φ",
                        "description": "This setting is generated dynamically",
                        "type": "int",
                        "default_value": 0,
                        "enabled": True,
                        "value": "phi_master"
                    },
                    "y+phi": {  # Make sure this name is unique!
                        "label": "+y φ",
                        "description": "This setting is generated dynamically",
                        "type": "int",
                        "default_value": 0,
                        "enabled": True,
                        "value": "phi_master"
                    },
                    "y-phi": {  # Make sure this name is unique!
                        "label": "-y φ",
                        "description": "This setting is generated dynamically",
                        "type": "int",
                        "default_value": 0,
                        "enabled": True,
                        "value": "phi_master"
                    }

                }
            }
        }