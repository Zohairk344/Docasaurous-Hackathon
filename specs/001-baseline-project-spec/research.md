# Research & Decisions

**Date**: 2025-12-07
**Prerequisites**: `plan.md`

## 1. Technology Stack Selection

-   **Decision**: The technology stack is adopted as-is from the project constitution.
-   **Rationale**: The `/speckit.constitution` command established a strict, non-negotiable set of technologies for this project to ensure consistency and quality. All architectural and implementation choices are derived directly from these constitutional requirements.
-   **Alternatives considered**: None. The constitution is the single source of truth for technology choices.

## 2. Key Architectural Decisions

### 2.1. Monorepo Structure
-   **Decision**: A monorepo with two primary directories, `frontend` and `backend`, will be used.
-   **Rationale**: This structure provides a clear separation of concerns between the Docusaurus frontend and the FastAPI backend, while keeping all project code in a single repository for easier management and versioning. This is a standard and effective pattern for full-stack web applications.

### 2.2. Authentication Flow
-   **Decision**: Authentication will be delegated entirely to `better-auth.com`. The backend will only be responsible for validating the JWT provided by the auth service.
-   **Rationale**: Offloading authentication to a dedicated third-party service is a security best practice. It reduces the attack surface of our application and removes the complexity of managing user credentials and sessions.

### 2.3. RAG Pipeline
-   **Decision**: The RAG (Retrieval-Augmented Generation) pipeline will use a standalone Python script for data ingestion.
-   **Rationale**: Separating the ingestion process from the main application runtime allows for more controlled and efficient embedding of the textbook content. It can be run as a separate batch process whenever the book content is updated, without affecting the live API.
