class AudioProcessor:

    def __init__(self):
        self.input_audio = None
        self.output_audio = None
        self.selected_voice = None

    def set_voice(self, voice):
        self.selected_voice = voice

    def load_audio(self, audio_path):
        self.input_audio = audio_path

    def process(self):
        if not self.input_audio:
            return {
                "success": False,
                "message": "لم يتم تحديد ملف صوتي"
            }

        if not self.selected_voice:
            return {
                "success": False,
                "message": "يرجى اختيار شخصية صوتية"
            }

        return {
            "success": False,
            "message": "محرك تحويل الصوت لم يتم ربطه بعد"
        }
