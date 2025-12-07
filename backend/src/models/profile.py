from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum as PyEnum

class ExperienceLevel(str, PyEnum):
    BEGINNER = "Beginner"
    INTERMEDIATE = "Intermediate"
    ADVANCED = "Advanced"

class UserProfileCreate(BaseModel):
    software_experience: ExperienceLevel = Field(default=ExperienceLevel.BEGINNER)
    hardware_experience: ExperienceLevel = Field(default=ExperienceLevel.BEGINNER)
    ai_ml_familiarity: ExperienceLevel = Field(default=ExperienceLevel.BEGINNER)
    robotics_exposure: ExperienceLevel = Field(default=ExperienceLevel.BEGINNER)

class UserProfileUpdate(UserProfileCreate):
    # All fields are optional for update
    software_experience: Optional[ExperienceLevel] = None
    hardware_experience: Optional[ExperienceLevel] = None
    ai_ml_familiarity: Optional[ExperienceLevel] = None
    robotics_exposure: Optional[ExperienceLevel] = None

class UserProfileOut(UserProfileCreate):
    user_id: str # Assuming user_id is a string representation of UUID
    # Add any other fields that should be returned, e.g., created_at, updated_at
    class Config:
        from_attributes = True
