# app/services/tts_client.py
import os
import uuid
from app.core.config import settings

# intentamos importar gTTS, pero no rompemos si no está
try:
    from gtts import gTTS
    _HAS_GTTS = True
except Exception as e:
    print("⚠️ gTTS no disponible:", e)
    _HAS_GTTS = False

def synthesize_audio(text: str):
    """
    Devuelve (audio_url, duration_seconds)
    Si no hay gTTS instalado, devuelve un audio_url de mentira y duration 0.
    """
    # carpeta de audio (filesystem)
    audio_dir = settings.AUDIO_DIR
    os.makedirs(audio_dir, exist_ok=True)

    audio_id = str(uuid.uuid4())
    filename = f"{audio_id}.mp3"
    file_path = os.path.join(audio_dir, filename)

    if not _HAS_GTTS:
        # no rompemos, solo devolvemos algo que el frontend pueda mostrar
        fake_url = f"/media/audio/{filename}"
        return fake_url, 0

    # generar audio real
    tts = gTTS(text=text, lang="es")
    tts.save(file_path)

    # url pública (tú ya montaste /media en main)
    audio_url = f"/media/audio/{filename}"

    # no sabemos la duración real sin ffmpeg, así que devolvemos None o 0
    return audio_url, 0
