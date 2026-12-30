from config import APP_NAME, APP_VERSION, APP_LANGUAGE
from app.voices import VOICES, VOICE_CATEGORIES
from app.audio import AUDIO_SETTINGS
from app.interface.controller import AppController


def get_app_info():
    return {
        "name": APP_NAME,
        "version": APP_VERSION,
        "language": APP_LANGUAGE,
        "voices_count": len(VOICES),
        "categories": VOICE_CATEGORIES,
        "audio_settings": AUDIO_SETTINGS
    }


def start_app():
    return AppController()
