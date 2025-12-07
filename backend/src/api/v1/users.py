from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import Annotated
import uuid # Needed for creating a dummy user if it doesn't exist

from backend.src.core.db import get_db
from backend.src.models.user import User, UserProfile # Import User
from backend.src.models.profile import UserProfileCreate # Import the new Pydantic model
from backend.src.models.base import APIResponse

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/profile", response_model=APIResponse[str])
async def create_or_update_user_profile(
    profile_data: UserProfileCreate,
    db: Annotated[Session, Depends(get_db)]
):
    # In a real scenario, this user_id would come from the authenticated user context (JWT)
    # For now, we'll use a dummy_user_id and ensure a User entry exists
    dummy_user_id = uuid.UUID("a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11") # Static UUID for testing

    # Check if user exists, if not, create a dummy one
    user = db.query(User).filter(User.id == dummy_user_id).first()
    if not user:
        # This is a simplification; actual user creation would be handled by better-auth callback
        user = User(id=dummy_user_id, email=f"user_{dummy_user_id.hex}@example.com")
        db.add(user)
        db.flush() # Flush to make the user available for profile linking

    # Check if profile already exists for this user
    existing_profile = db.query(UserProfile).filter(UserProfile.user_id == dummy_user_id).first()

    if existing_profile:
        # Update existing profile
        for field, value in profile_data.model_dump().items(): # Use model_dump() for Pydantic v2
            setattr(existing_profile, field, value)
    else:
        # Create new profile
        new_profile = UserProfile(user_id=dummy_user_id, **profile_data.model_dump())
        db.add(new_profile)

    db.commit()
    db.refresh(user) # Refresh user to get updated profile relationship if needed
    return APIResponse(message="User profile saved successfully")