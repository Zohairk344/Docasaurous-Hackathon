# Quickstart: Physical AI & Humanoid Robotics Textbook Platform

**Date**: 2025-12-07
**Prerequisites**: `plan.md`

This guide provides instructions for setting up the development environment and running the project locally.

## 1. Prerequisites

-   **Node.js**: v18 or later (for Docusaurus frontend).
-   **Python**: v3.11 or later (for FastAPI backend).
-   **Git**: For cloning the repository.
-   **API Keys**: You must have accounts and API keys for the following services:
    -   OpenAI
    -   Qdrant Cloud
    -   Neon (Postgres)
    -   better-auth.com

## 2. Environment Setup

### 2.1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-name>
```

### 2.2. Backend Setup
1.  Navigate to the `backend` directory:
    ```bash
    cd backend
    ```
2.  Create a Python virtual environment:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4.  Create a `.env` file and add your API keys and database URL:
    ```dotenv
    OPENAI_API_KEY="sk-..."
    QDRANT_API_KEY="..."
    QDRANT_URL="..."
    NEON_DATABASE_URL="postgresql://..."
    BETTER_AUTH_CLIENT_ID="..."
    BETTER_AUTH_CLIENT_SECRET="..."
    ```

### 2.3. Frontend Setup
1.  Navigate to the `frontend` directory:
    ```bash
    cd ../frontend
    ```
2.  Install dependencies:
    ```bash
    npm install
    ```

## 3. Running the Application

### 3.1. Run the Backend Server
1.  Ensure you are in the `backend` directory with your virtual environment activated.
2.  Start the Uvicorn server:
    ```bash
    uvicorn src.main:app --reload
    ```
3.  The backend API will be available at `http://localhost:8000`.

### 3.2. Run the Frontend Application
1.  Ensure you are in the `frontend` directory.
2.  Start the Docusaurus development server:
    ```bash
    npm start
    ```
3.  The textbook platform will be available at `http://localhost:3000`.

## 4. First-Time Setup: RAG Ingestion
Before the AI search functionality will work, you need to populate the Qdrant vector database with the textbook content.

1.  Ensure the backend server is running.
2.  Run the ingestion script from the `backend` directory:
    ```bash
    python src/scripts/ingest.py
    ```
3.  This script will parse all Markdown files in `frontend/docs/`, chunk them, generate embeddings using the OpenAI API, and upload them to your Qdrant collection. This may take some time.
