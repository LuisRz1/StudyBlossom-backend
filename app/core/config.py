import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # DB / IA
    DATABASE_URL = os.getenv("DATABASE_URL")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    # Auth (si ya lo tienes)
    JWT_SECRET = os.getenv("JWT_SECRET", "change_me")
    JWT_ALG = os.getenv("JWT_ALG", "HS256")
    JWT_EXPIRE_MIN = int(os.getenv("JWT_EXPIRE_MIN", "60"))

    # -------- AUDIO --------
    # filesystem | s3  (para MVP: filesystem)
    AUDIO_BACKEND = os.getenv("AUDIO_BACKEND", "filesystem")

    # carpeta donde se guardan los mp3 (por defecto ./storage/audio)
    AUDIO_DIR = os.getenv("AUDIO_DIR", "./storage/audio")

    # (solo si en el futuro usas S3)
    S3_BUCKET = os.getenv("S3_BUCKET")
    S3_REGION = os.getenv("S3_REGION", "us-east-1")
    S3_ACCESS_KEY = os.getenv("S3_ACCESS_KEY")
    S3_SECRET_KEY = os.getenv("S3_SECRET_KEY")

settings = Settings()
