from sqlalchemy import Column, String, Enum, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
import enum

from backend.src.core.db import Base

class ExperienceLevel(str, enum.Enum):
    beginner = "Beginner"
    intermediate = "Intermediate"
    advanced = "Advanced"

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String, unique=True, index=True, nullable=False)

    profile = relationship("UserProfile", uselist=False, back_populates="user")

class UserProfile(Base):
    __tablename__ = "user_profiles"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), primary_key=True)
    software_experience = Column(Enum(ExperienceLevel), default=ExperienceLevel.beginner)
    hardware_experience = Column(Enum(ExperienceLevel), default=ExperienceLevel.beginner)
    ai_ml_familiarity = Column(Enum(ExperienceLevel), default=ExperienceLevel.beginner)
    robotics_exposure = Column(Enum(ExperienceLevel), default=ExperienceLevel.beginner)

    user = relationship("User", back_populates="profile")
