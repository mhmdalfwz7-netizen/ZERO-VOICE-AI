from app.audio.settings import AUDIO_SETTINGS


class SettingsScreen:

    def get_settings(self):
        return AUDIO_SETTINGS

    def set_quality(self, quality):
        AUDIO_SETTINGS["quality"] = quality

    def set_connection(self, connection):
        AUDIO_SETTINGS["connection"] = connection

    def set_recording(self, enabled):
        AUDIO_SETTINGS["recording"] = enabled

    def set_live_voice(self, enabled):
        AUDIO_SETTINGS["live_voice"] = enabled
