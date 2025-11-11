from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.schemas import TopicCreate, TopicOut
from app.models import Topic
from app.routers.auth_router import get_current_user, User

router = APIRouter(prefix="/topics", tags=["Topics"])

@router.post("", response_model=TopicOut, status_code=201)
def create_topic(payload: TopicCreate,
                 db: Session = Depends(get_db),
                 user: User = Depends(get_current_user)):
    topic = Topic(
        user_id=user.id,
        title=payload.title,
        theme=payload.theme,          # <-- guarda el tema
        keywords=payload.keywords
    )
    db.add(topic); db.commit(); db.refresh(topic)
    return topic

@router.get("", response_model=list[TopicOut])
def list_topics(db: Session = Depends(get_db),
                user: User = Depends(get_current_user)):
    return (db.query(Topic)
              .filter(Topic.user_id == user.id)
              .order_by(Topic.id.desc())
              .all())
