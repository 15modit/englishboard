"""
Settings manager using QSettings for persistence
"""
from PySide6.QtCore import QSettings

class SettingsManager:
    def __init__(self):
        self.qsettings = QSettings("MODIT Technologies", "MODIT EnglishBoard")

    def get(self, key, default=None):
        return self.qsettings.value(key, default)

    def set(self, key, value):
        self.qsettings.setValue(key, value)

    def get_theme(self):
        return self.get("appearance/theme", "light")

    def set_theme(self, theme):
        self.set("appearance/theme", theme)

    def get_recent_files(self):
        return self.get("files/recent", [])

    def add_recent_file(self, path):
        recents = self.get_recent_files()
        if path in recents:
            recents.remove(path)
        recents.insert(0, path)
        # keep 10
        recents = recents[:10]
        self.set("files/recent", recents)
