# Quickstart: Physical AI & Humanoid Robotics Textbook Platform

This guide provides instructions for setting up and running the project locally.

## Prerequisites

-   Node.js and npm (for Docusaurus frontend)
-   Python 3.11+ and pip (for FastAPI backend)
-   Docker (optional, for running dependencies)
-   API keys for:
    -   OpenAI
    -   Qdrant Cloud
    -   Neon
    -   better-auth.com

## Setup

1.  **Clone the repository.**
2.  **Frontend**:
    ```bash
    cd frontend
    npm install
    ```
3.  **Backend**:
    ```bash
    cd backend
    pip install -r requirements.txt
    ```
4.  **Environment Variables**:
    -   Create a `.env` file in the `backend` directory.
    -   Add the necessary API keys and database URLs.

## Running the Application

1.  **Backend**:
    ```bash
    cd backend
    uvicorn main:app --reload
    ```
2.  **Frontend**:
    ```bash
    cd frontend
    npm start
    ```

The Docusaurus site will be available at `http://localhost:3000`.
The FastAPI backend will be available at `http://localhost:8000`.
