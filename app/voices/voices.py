from app.voices.categories import VOICE_CATEGORIES

VOICES = []

for category, count in VOICE_CATEGORIES.items():
    for number in range(1, count + 1):
        VOICES.append({
            "id": f"{len(VOICES) + 1:02d}",
            "category": category,
            "name": f"{category} {number}",
            "language": "ar"
        })
