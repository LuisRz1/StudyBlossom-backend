from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.schemas import GenerationRequest, GenerationResponse
from app.routers.auth_router import get_current_user, User
from app.models.topic import Topic

router = APIRouter(prefix="/feynman", tags=["Feynman"])

def _ensure_topic(topic_id, user_id, db: Session):
    topic = db.get(Topic, topic_id)
    if not topic or str(topic.user_id) != str(user_id):
        raise HTTPException(status_code=404, detail="Tema no existe o no te pertenece")
    return topic

@router.post("/text", response_model=GenerationResponse)
def feynman_text(data: GenerationRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    _ensure_topic(data.topic_id, user.id, db)
    # IMPORT LAZY aquí para no romper /docs si falta google-generativeai
    from app.services.feynman_service import generate_text_db
    return generate_text_db(db, data.topic_id, data.keywords)

@router.post("/visual", response_model=GenerationResponse)
def feynman_visual(data: GenerationRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    _ensure_topic(data.topic_id, user.id, db)
    from app.services.feynman_service import generate_visual_db
    return generate_visual_db(db, data.topic_id, data.keywords)

@router.post("/audio", response_model=GenerationResponse)
def feynman_audio(data: GenerationRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    _ensure_topic(data.topic_id, user.id, db)
    from app.services.feynman_service import generate_audio_db
    return generate_audio_db(db, data.topic_id, data.keywords)
