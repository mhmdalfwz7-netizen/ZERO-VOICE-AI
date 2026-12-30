from app.interface import HomeScreen, VoiceScreen, SettingsScreen


class AppController:

    def __init__(self):
        self.home = HomeScreen()
        self.voices = VoiceScreen()
        self.settings = SettingsScreen()
        self.current_screen = "home"

    def open_home(self):
        self.current_screen = "home"

    def open_voices(self):
        self.current_screen = "voices"

    def open_settings(self):
        self.current_screen = "settings"
