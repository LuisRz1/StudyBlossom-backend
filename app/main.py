# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

from app.core.db import init_db
from app.core.config import settings

app = FastAPI(
    title="Feynman API",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

# 1) MIDDLEWARE SIEMPRE AQUÍ, no en startup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],    # cambia en prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2) Static (si usas filesystem)
if getattr(settings, "AUDIO_BACKEND", "filesystem") == "filesystem":
    os.makedirs(settings.AUDIO_DIR, exist_ok=True)
    root_storage = os.path.abspath(os.path.join(settings.AUDIO_DIR, ".."))
    app.mount("/media", StaticFiles(directory=root_storage), name="media")


@app.on_event("startup")
def on_startup():
    # crea tablas; si la DB no existe te imprimirá error pero la app arranca
    try:
        init_db()
        print("DB inicializada ✅")
    except Exception as e:
        print("⚠️ No se pudo inicializar la DB:", e)

    # importa routers aquí dentro de la función para evitar problemas de import circular
    from app.routers import auth_router, topics_router
    app.include_router(auth_router.router)
    app.include_router(topics_router.router)

    # feynman a veces falla por google-generativeai, lo hacemos seguro
    try:
        from app.routers import feynman_router
        app.include_router(feynman_router.router)
    except Exception as e:
        print("⚠️ Feynman no cargó:", e)


@app.get("/")
def root():
    return {"ok": True}
