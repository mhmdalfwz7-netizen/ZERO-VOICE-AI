from app.voices.manager import VoiceManager


class VoiceScreen:

    def __init__(self):
        self.manager = VoiceManager()
        self.selected_voice = None

    def get_categories(self):
        return self.manager.get_categories()

    def get_voices(self, category):
        return self.manager.get_voices_by_category(category)

    def select_voice(self, voice_id):
        voice = self.manager.get_voice_by_id(voice_id)

        if voice:
            self.selected_voice = voice
            return voice

        return None
