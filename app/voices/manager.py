from app.voices import VOICES, VOICE_CATEGORIES


class VoiceManager:

    def get_all_voices(self):
        return VOICES

    def get_categories(self):
        return list(VOICE_CATEGORIES.keys())

    def get_voices_by_category(self, category):
        return [
            voice for voice in VOICES
            if voice["category"] == category
        ]

    def get_voice_by_id(self, voice_id):
        for voice in VOICES:
            if voice["id"] == voice_id:
                return voice

        return None
