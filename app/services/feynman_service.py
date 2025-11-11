from sqlalchemy.orm import Session
from uuid import UUID
from app.services.gemini_client import ask_gemini, _pick_model
from app.services.tts_client import synthesize_audio
from app.models import Generation, Mode, TextResult, VisualResult, AudioResult
from app.models.topic import Topic

def _get_topic_or_raise(db: Session, topic_id: UUID) -> Topic:
    topic = db.get(Topic, topic_id)
    if not topic:
        raise ValueError("Topic no encontrado")
    return topic

# TEXT
def generate_text_db(db: Session, topic_id: UUID, keywords: str | None):
    topic = _get_topic_or_raise(db, topic_id)
    topic_keywords = keywords or (topic.keywords or "ninguna")

    prompt = f"""
Aplica el Método Feynman para el tema: "{topic.theme}".
Genera un máximo de 5 pasos simples (máx 35 palabras por paso),
cada uno de los pasos tiene que tener un titulo y una explicación claramente señaladas.
Área de desarrollo: {topic_keywords}.
"""
    model_used = _pick_model()
    content = ask_gemini(prompt)

    gen = Generation(topic_id=topic_id, mode=Mode.text, model_used=model_used)
    db.add(gen); db.flush()
    db.add(TextResult(generation_id=gen.id, content=content))
    db.commit(); db.refresh(gen)

    return {"id": gen.id, "mode": "text", "content": content}

# VISUAL
def generate_visual_db(db: Session, topic_id: UUID, keywords: str | None):
    topic = _get_topic_or_raise(db, topic_id)
    topic_keywords = keywords or (topic.keywords or "ninguna")

    prompt = f"""
Crea 3 tarjetas tipo flashcard sobre "{topic.theme}".
Cada tarjeta: Pregunta (≤10 palabras) y Respuesta (≤25 palabras).
Área de desarrollo: {topic_keywords}.
Formato:
1. Pregunta: ...
   Respuesta: ...
"""
    model_used = _pick_model()
    content = ask_gemini(prompt)

    gen = Generation(topic_id=topic_id, mode=Mode.visual, model_used=model_used)
    db.add(gen); db.flush()
    db.add(VisualResult(generation_id=gen.id, content=content))
    db.commit(); db.refresh(gen)

    return {"id": gen.id, "mode": "visual", "content": content}

# AUDIO
def generate_audio_db(db: Session, topic_id: UUID, keywords: str | None):
    topic = _get_topic_or_raise(db, topic_id)
    topic_keywords = keywords or (topic.keywords or "ninguna")

    prompt = f"""
Crea un guion narrado usando el Método Feynman para el tema "{topic.theme}".
El guion debe tener máximo cinco pasos. Usa un lenguaje natural, simple y didáctico, 
con un máximo de 50 palabras por paso. 
No uses negritas, asteriscos, símbolos, saltos de línea especiales ni etiquetas como "narrador:". 
Solo escribe texto limpio, directamente listo para ser leído.
No te olvides de presentar el tema del que vas a hablar y despedirte con un Muchas gracias o algo parecido
Area de desarrollo: {topic_keywords}.
"""
    model_used = _pick_model()
    script = ask_gemini(prompt)
    audio_url, duration = synthesize_audio(script)

    gen = Generation(topic_id=topic_id, mode=Mode.audio, model_used=model_used)
    db.add(gen); db.flush()
    db.add(AudioResult(generation_id=gen.id, script_md=script, audio_url=audio_url, duration_sec=int(duration)))
    db.commit(); db.refresh(gen)

    return {"id": gen.id, "mode": "audio", "content": script + f"\n\n🔊 {audio_url}", "duration": float(duration)}
