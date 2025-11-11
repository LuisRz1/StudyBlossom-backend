# app/services/gemini_client.py
from app.core.config import settings

try:
    import google.generativeai as genai
    genai.configure(api_key=settings.GEMINI_API_KEY)
    _GOOGLE_AVAILABLE = True
except Exception as e:
    print("⚠️ Gemini no disponible:", e)
    _GOOGLE_AVAILABLE = False

_PREFERRED = [
    "gemini-1.5-flash-002",
    "gemini-1.5-flash",
    "gemini-1.5-flash-latest",
    "gemini-1.0-pro",
]

_SELECTED_MODEL = None

def _pick_model():
    global _SELECTED_MODEL
    if _SELECTED_MODEL:
        return _SELECTED_MODEL

    if not _GOOGLE_AVAILABLE:
        # devolvemos un nombre dummy
        _SELECTED_MODEL = "gemini-missing"
        return _SELECTED_MODEL

    try:
        models = list(genai.list_models())
        supported = {
            m.name.split("/")[-1]
            for m in models
            if "generateContent" in getattr(m, "supported_generation_methods", [])
        }
        for m in _PREFERRED:
            if m in supported:
                _SELECTED_MODEL = m
                return m
        if supported:
            _SELECTED_MODEL = sorted(supported)[0]
            return _SELECTED_MODEL
    except Exception as e:
        print("No se pudo listar modelos:", e)

    _SELECTED_MODEL = _PREFERRED[-1]
    return _SELECTED_MODEL

def ask_gemini(prompt: str) -> str:
    if not _GOOGLE_AVAILABLE:
        return "Gemini no está instalado en el servidor. Instala `google-generativeai`."
    try:
        model_name = _pick_model()
        model = genai.GenerativeModel(model_name)
        resp = model.generate_content(prompt)
        return (resp.text or "").strip() or "No se obtuvo texto del modelo."
    except Exception as e:
        return f"Error al usar Gemini: {str(e)}"
