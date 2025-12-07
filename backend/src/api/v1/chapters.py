from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from typing import Annotated
import os
import requests # For calling LLM API
import json # To parse LLM API response

from backend.src.core.db import get_db
from backend.src.models.user import UserProfile, ExperienceLevel
from backend.src.models.base import APIResponse
from backend.src.core.cache import cache # Import the cache object

router = APIRouter(prefix="/chapters", tags=["chapters"])

@router.get("/{chapter_id}/personalize", response_model=APIResponse[dict])
async def personalize_chapter(
    chapter_id: str,
    level: ExperienceLevel = ExperienceLevel.beginner, # Default level
    db: Annotated[Session, Depends(get_db)]
):
    # Generate cache key
    cache_key = f"personalize_{chapter_id}_{level.value}"
    
    # Try to retrieve from cache
    cached_content = cache.get(cache_key)
    if cached_content:
        return APIResponse(data={"chapter_id": chapter_id, "level": level.value, "content": cached_content})

    # This is a placeholder for actual chapter content retrieval
    # In a real scenario, you'd fetch the original markdown content of the chapter
    original_content = f"This is the original content of chapter {chapter_id} aimed at a general audience."
    
    # --- Actual Gemini API call ---
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    gemini_api_url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={gemini_api_key}"

    if not gemini_api_key:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Gemini API key not configured."
        )
    
    # In a real application, you'd integrate a proper Gemini client library
    # For now, a direct HTTP call as a placeholder
    prompt = (
        f"Rewrite the following content from a textbook chapter '{chapter_id}' "
        f"for a user with {level.value} experience in the context of Physical AI & Humanoid Robotics. "
        f"Preserve all markdown formatting, including code blocks. Do not add any conversational text, just the rewritten content."
        f"\n\nOriginal Content:\n\n{original_content}"
    )

    headers = {
        "Content-Type": "application/json"
    }
    data = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    try:
        response = requests.post(gemini_api_url, headers=headers, data=json.dumps(data))
        response.raise_for_status() # Raise HTTPError for bad responses (4xx or 5xx)
        response_json = response.json()
        
        # Extract rewritten content from Gemini's response
        # The structure might vary slightly, so this is a common pattern
        personalized_content = response_json['candidates'][0]['content']['parts'][0]['text']
    except requests.exceptions.RequestException as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error calling Gemini API: {e}"
        )
    except (KeyError, IndexError) as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Unexpected Gemini API response format: {e}, Response: {response_json}"
        )
    # --- End Gemini API call ---

    # Store in cache
    cache.set(cache_key, personalized_content)

    return APIResponse(data={"chapter_id": chapter_id, "level": level.value, "content": personalized_content})


@router.get("/{chapter_id}/translate", response_model=APIResponse[dict])
async def translate_chapter(
    chapter_id: str,
    lang: str = "ur" # Default to Urdu
):
    # Generate cache key for translation
    cache_key = f"translate_{chapter_id}_{lang}"

    # Try to retrieve from cache
    cached_content = cache.get(cache_key)
    if cached_content:
        return APIResponse(data={"chapter_id": chapter_id, "language": lang, "content": cached_content})

    # This is a placeholder for actual chapter content retrieval
    # In a real scenario, you'd fetch the original markdown content of the chapter
    original_content = f"This is the original English content of chapter {chapter_id}."

    # --- Actual Gemini API call for translation ---
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    gemini_api_url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={gemini_api_key}"

    if not gemini_api_key:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Gemini API key not configured."
        )

    prompt = (
        f"Translate the following English content from a textbook chapter '{chapter_id}' to {lang}. "
        f"Preserve all markdown formatting, including code blocks, which should NOT be translated. "
        f"Do not add any conversational text, just the translated content."
        f"\n\nOriginal Content:\n\n{original_content}"
    )

    headers = {
        "Content-Type": "application/json"
    }
    data = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    try:
        response = requests.post(gemini_api_url, headers=headers, data=json.dumps(data))
        response.raise_for_status()
        response_json = response.json()
        translated_content = response_json['candidates'][0]['content']['parts'][0]['text']
    except requests.exceptions.RequestException as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error calling Gemini API for translation: {e}"
        )
    except (KeyError, IndexError) as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Unexpected Gemini API translation response format: {e}, Response: {response_json}"
        )
    # --- End Gemini API call ---

    # Store in cache
    cache.set(cache_key, translated_content)

    return APIResponse(data={"chapter_id": chapter_id, "language": lang, "content": translated_content})
