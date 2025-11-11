# app/models/user.py
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Boolean
from sqlalchemy.dialects.postgresql import UUID
from typing import Optional  # <-- IMPORTANTE
import uuid
from app.core.db import Base

class User(Base):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String)
    full_name: Mapped[Optional[str]]  # <-- antes era str | None
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    topics = relationship("Topic", back_populates="user", cascade="all, delete-orphan")
