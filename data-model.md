# Data Models: Physical AI & Humanoid Robotics Textbook Platform

This document defines the key data entities for the platform.

## User

Represents a student or user of the platform.

-   **user_id**: `string` (Primary Key, from better-auth.com)
-   **profile**: `object`
    -   **software_background**: `string`
    -   **hardware_background**: `string`
    -   **ml_ai_familiarity**: `string`
-   **created_at**: `timestamp`

## PersonalizedContentCache

Stores personalized versions of chapters to reduce API calls to OpenAI.

-   **cache_key**: `string` (Primary Key, e.g., `hash(chapter_url + user_id + skill_level)`)
-   **content**: `string` (The personalized markdown content)
-   **created_at**: `timestamp`
-   **expires_at**: `timestamp`

## TranslationCache

Stores translated versions of chapters.

-   **cache_key**: `string` (Primary Key, e.g., `hash(chapter_url + target_language)`)
-   **content**: `string` (The translated markdown content)
-   **created_at**: `timestamp`
-   **expires_at**: `timestamp`
