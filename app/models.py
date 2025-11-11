from sqlalchemy import Column, String, Float, Text, Enum
from app.core.db import Base
import enum

class Mode(str, enum.Enum):
    text = "text"
    visual = "visual"
    audio = "audio"

class Generation(Base):
    __tablename__ = "generations"

    id = Column(String, primary_key=True)
    topic = Column(String)
    mode = Column(Enum(Mode))
    response = Column(Text)
    duration = Column(Float, nullable=True)  # solo para audio
