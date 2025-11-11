# app/schemas.py
from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID

# ---------- AUTH ----------
class UserCreate(BaseModel):
    email: str = Field(min_length=5, max_length=254)
    password: str = Field(min_length=8, max_length=256)
    full_name: Optional[str] = None

class UserOut(BaseModel):
    id: UUID
    email: str
    full_name: Optional[str] = None

    class Config:
        orm_mode = True   # 👈 Pydantic 1 usa esto

class LoginIn(BaseModel):
    email: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ---------- TOPICS ----------
class TopicCreate(BaseModel):
    title: str
    theme: str
    keywords: Optional[str] = None

class TopicOut(BaseModel):
    id: UUID
    title: str
    theme: str
    keywords: Optional[str] = None

    class Config:
        orm_mode = True


# ---------- FEYNMAN ----------
class GenerationRequest(BaseModel):
    topic_id: UUID
    keywords: Optional[str] = None

class GenerationResponse(BaseModel):
    id: UUID
    mode: str
    content: str
    duration: Optional[float] = None
