# API Contracts

**Date**: 2025-12-07
**Prerequisites**: `spec.md`, `data-model.md`

This document defines the REST API for the backend services. All endpoints are prefixed with `/api/v1`. All endpoints require a valid JWT for authentication.

---

## 1. User Profile

### `POST /users/profile`
-   **Description**: Creates or updates a user's profile based on their answers to the onboarding questionnaire.
-   **Request Body**:
    ```json
    {
      "software_experience": "Beginner",
      "hardware_experience": "Intermediate",
      "ai_ml_familiarity": "Advanced",
      "robotics_exposure": "Beginner"
    }
    ```
-   **Responses**:
    -   `200 OK`: Profile created/updated successfully.
        ```json
        {
          "status": "success",
          "user_id": "user-uuid-123"
        }
        ```
    -   `400 Bad Request`: Invalid request body.
    -   `401 Unauthorized`: Invalid or missing JWT.

---

## 2. Content Personalization & Translation

### `GET /chapters/{chapter_id}/personalize`
-   **Description**: Rewrites a chapter's content based on the user's profile and a specified difficulty level.
-   **Path Parameters**:
    -   `chapter_id`: `string` (e.g., `module1-ros2`)
-   **Query Parameters**:
    -   `level`: `string` (`Beginner`, `Intermediate`, `Advanced`). If not provided, defaults based on the user's profile.
-   **Responses**:
    -   `200 OK`: Returns the personalized chapter content.
        ```json
        {
          "chapter_id": "module1-ros2",
          "level": "Beginner",
          "content": "# Personalized Markdown Content..."
        }
        ```
    -   `401 Unauthorized`: Invalid or missing JWT.
    -   `404 Not Found`: Chapter not found.
    -   `500 Internal Server Error`: AI service failure.

### `GET /chapters/{chapter_id}/translate`
-   **Description**: Translates a chapter's content into a specified language.
-   **Path Parameters**:
    -   `chapter_id`: `string` (e.g., `module1-ros2`)
-   **Query Parameters**:
    -   `lang`: `string` (e.g., `ur`). Defaults to Urdu.
-   **Responses**:
    -   `200 OK`: Returns the translated chapter content.
        ```json
        {
          "chapter_id": "module1-ros2",
          "language": "ur",
          "content": "# Translated Markdown Content..."
        }
        ```
    -   `401 Unauthorized`: Invalid or missing JWT.
    -   `404 Not Found`: Chapter not found.
    -   `500 Internal Server Error`: Translation service failure.

---

## 3. RAG (Retrieval-Augmented Generation)

### `POST /rag/ask`
-   **Description**: Answers a general question using the RAG pipeline.
-   **Request Body**:
    ```json
    {
      "query": "What is a ROS 2 node?"
    }
    ```
-   **Responses**:
    -   `200 OK`: Returns the AI-generated answer.
        ```json
        {
          "query": "What is a ROS 2 node?",
          "answer": "A ROS 2 node is...",
          "sources": [
            {"chapter_id": "module1-ros2", "chunk_index": 5},
            {"chapter_id": "module1-ros2", "chunk_index": 7}
          ]
        }
        ```
    -   `400 Bad Request`: Invalid request body.
    -   `401 Unauthorized`: Invalid or missing JWT.
    -   `500 Internal Server Error`: RAG pipeline failure.

### `POST /rag/ask-selection`
-   **Description**: Answers a question based on a user-selected passage of text.
-   **Request Body**:
    ```json
    {
      "query": "What does this mean?",
      "context": "The selected passage of text from the chapter."
    }
    ```
-   **Responses**:
    -   `200 OK`: Returns the AI-generated answer.
        ```json
        {
          "query": "What does this mean?",
          "answer": "This means that...",
          "sources": []
        }
        ```
    -   `400 Bad Request`: Invalid request body.
    -   `401 Unauthorized`: Invalid or missing JWT.
    -   `500 Internal Server Error`: RAG pipeline failure.

### `POST /rag/embed` (Admin/Internal Endpoint)
-   **Description**: Triggers the RAG ingestion process. This is intended for internal use or to be called by an admin script, not the main frontend.
-   **Request Body**: (Optional)
    ```json
    {
      "force_reingest": true
    }
    ```
-   **Responses**:
    -   `202 Accepted`: Ingestion process started.
        ```json
        {
          "status": "ingestion_started",
          "job_id": "ingestion-job-uuid-456"
        }
        ```
    -   `401 Unauthorized`: Invalid or missing JWT/Admin API Key.
