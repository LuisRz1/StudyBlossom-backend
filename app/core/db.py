from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings

# Evita cuelgues si la DB no responde (5s) y chequea conexiones
engine = create_engine(
    settings.DATABASE_URL,
    echo=False,               # pon True si quieres ver el SQL
    future=True,
    pool_pre_ping=True,
    connect_args={"connect_timeout": 5}  # psycopg2
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    # Importa modelos ANTES de crear tablas
    import app.models  # <- importante
    Base.metadata.create_all(bind=engine)

def quick_ping():
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
