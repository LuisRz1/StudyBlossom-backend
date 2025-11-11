# app/models/generation.py
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Enum, ForeignKey, Integer, Text
from sqlalchemy.dialects.postgresql import UUID
from typing import Optional
import uuid
import enum

from app.core.db import Base  # usa SIEMPRE este Base

class Mode(str, enum.Enum):
    text = "text"
    visual = "visual"
    audio = "audio"

class Generation(Base):
    __tablename__ = "generations"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    topic_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("topics.id", ondelete="CASCADE")
    )
    mode: Mapped[Mode] = mapped_column(Enum(Mode, name="mode", native_enum=False))

    # aquí estaba el problema: str | None → Optional[str]
    model_used: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    topic = relationship("Topic", back_populates="generations")
    text_result = relationship(
        "TextResult", back_populates="generation", uselist=False, cascade="all, delete-orphan"
    )
    visual_result = relationship(
        "VisualResult", back_populates="generation", uselist=False, cascade="all, delete-orphan"
    )
    audio_result = relationship(
        "AudioResult", back_populates="generation", uselist=False, cascade="all, delete-orphan"
    )

class TextResult(Base):
    __tablename__ = "text_results"

    generation_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("generations.id", ondelete="CASCADE"),
        primary_key=True,
    )
    content: Mapped[str] = mapped_column(Text)

    generation = relationship("Generation", back_populates="text_result")

class VisualResult(Base):
    __tablename__ = "visual_results"

    generation_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("generations.id", ondelete="CASCADE"),
        primary_key=True,
    )
    content: Mapped[str] = mapped_column(Text)

    generation = relationship("Generation", back_populates="visual_result")

class AudioResult(Base):
    __tablename__ = "audio_results"

    generation_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("generations.id", ondelete="CASCADE"),
        primary_key=True,
    )
    script_md: Mapped[str] = mapped_column(Text)
    audio_url: Mapped[str] = mapped_column(String)
    duration_sec: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)

    generation = relationship("Generation", back_populates="audio_result")
