import tempfile

import requests
import winsound

ELEVEN_API_KEY = "API_KEY"
VOICE_ID = "VOICE_ID"

def speak(text):
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"
    headers = {
        "xi-api-key": ELEVEN_API_KEY,
        "Content-Type": "application/json"
    }
    payload = {
        "text": text,
        "voice_settings": {"stability": 0.5, "similarity_boost": 0.5}
    }

    response = requests.post(url, json=payload, headers=headers)
    if response.status_code != 200:
        print("Failed to generate audio:", response.text)
        return

    # Save temporary WAV file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
        tmp_file.write(response.content)
        tmp_path = tmp_file.name

    try:
        winsound.PlaySound(tmp_path, winsound.SND_FILENAME)
    except Exception as e:
        print("Failed to play audio:", e)
    finally:
        import os
        os.remove(tmp_path)