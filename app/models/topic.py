# app/models/topic.py
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Text, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from typing import Optional
import uuid

from app.core.db import Base  # usa SIEMPRE el Base de core/db

class Topic(Base):
    __tablename__ = "topics"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE")
    )

    # visible (ej. "Matemática II")
    title: Mapped[str] = mapped_column(String)

    # lo que se manda a la IA
    theme: Mapped[str] = mapped_column(Text)

    # opcional
    keywords: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    user = relationship("User", back_populates="topics")
    generations = relationship(
        "Generation", back_populates="topic", cascade="all, delete-orphan"
    )
