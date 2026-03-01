# Settings.py
from UM.Settings.AdditionalSettingDefinitionsAppender import AdditionalSettingDefinitionsAppender


from UM.i18n import i18nCatalog

catalog = i18nCatalog("my_custom_settings")

class Settings(AdditionalSettingDefinitionsAppender):
    def __init__(self):
        super().__init__(catalog)
        self.setPluginId("MyPluginThatAddsSettings")
        self.setVersion("1.0.0")

    def getAdditionalSettingDefinitions(self):
        return {
            "experimental": {
                "label": "My Custom Settings",
                "children": {
                    "phi_master": {
                        "label": "Master φ",
                        "description": "Global phi value applied to all directions",
                        "type": "int",
                        "default_value": 30,
                        "minimum_value": 0,
                        "maximum_value": 45,
                        "enabled": True,

                    }

                }
            }
        }