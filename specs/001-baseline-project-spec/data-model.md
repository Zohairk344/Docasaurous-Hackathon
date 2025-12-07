# Data Model

**Date**: 2025-12-07
**Prerequisites**: `spec.md`

This document defines the key data entities for the Physical AI & Humanoid Robotics Textbook Platform, as derived from the feature specification.

## 1. User
Represents a learner on the platform.

-   **Description**: Stores the user's identity and links to their profile. Authentication itself is handled by `better-auth.com`.
-   **Attributes**:
    -   `id`: `UUID` (Primary Key). A unique identifier for the user, likely provided by the auth service.
    -   `email`: `String`. The user's email address.
    -   `created_at`: `DateTime`. Timestamp of user creation.

## 2. UserProfile
Stores the user's personalization preferences, gathered from the initial questionnaire.

-   **Description**: This entity is used by the personalization engine to tailor content.
-   **Relationships**: One-to-One with `User`.
-   **Attributes**:
    -   `user_id`: `UUID` (Foreign Key to `User.id`).
    -   `software_experience`: `Enum` (`'Beginner'`, `'Intermediate'`, `'Advanced'`).
    -   `hardware_experience`: `Enum` (`'Beginner'`, `'Intermediate'`, `'Advanced'`).
    -   `ai_ml_familiarity`: `Enum` (`'Beginner'`, `'Intermediate'`, `'Advanced'`).
    -   `robotics_exposure`: `Enum` (`'Beginner'`, `'Intermediate'`, `'Advanced'`).
    -   `updated_at`: `DateTime`. Timestamp of the last profile update.

## 3. Chapter
Represents a single chapter of the textbook.

-   **Description**: This is a logical entity. The content itself is stored as Markdown files in the `frontend/docs/` directory. The database does not store chapter content.
-   **Attributes**:
    -   `id`: `String`. A unique slug representing the chapter (e.g., `module1-ros2`). This will correspond to the file path.

## 4. ContentCache
Represents a cached, modified version of a chapter.

-   **Description**: Used to store personalized or translated versions of chapters to improve performance and reduce redundant API calls to OpenAI or translation services.
-   **Attributes**:
    -   `cache_key`: `String` (Primary Key). A unique key generated from the chapter ID, user ID (for personalization), and language. E.g., `module1-ros2:user123:beginner` or `module1-ros2:en-ur`.
    -   `content`: `Text`. The full, modified Markdown content of the chapter.
    -   `created_at`: `DateTime`. Timestamp of when the cache entry was created.
    -   `expires_at`: `DateTime`. Timestamp indicating when the cache entry should be considered stale.

## 5. VectorEmbedding
Represents a chunk of text from a chapter and its vector.

-   **Description**: This entity resides in the Qdrant Cloud vector database, not the primary Postgres database. It is used by the RAG system for similarity searches.
-   **Attributes**:
    -   `id`: `UUID`. A unique identifier for the chunk.
    -   `vector`: `Array<Float>`. The high-dimensional vector representation of the content.
    -   `payload`: `Object`.
        -   `content`: `String`. The raw text chunk.
        -   `chapter_id`: `String`. The ID of the chapter this chunk belongs to.
        -   `chunk_index`: `Integer`. The sequential index of the chunk within the chapter.
