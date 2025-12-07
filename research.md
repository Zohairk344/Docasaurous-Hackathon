# Research & Decisions: Physical AI & Humanoid Robotics Textbook Platform

## Summary

The technical stack for this project was mandated by the constitution. This document records the specified technologies. No alternative research was conducted.

## Decisions

- **Frontend**: Docusaurus v3
  - **Rationale**: Mandated by constitution. It's a modern static site generator that uses React, making it ideal for content-heavy sites with custom components.
- **Backend**: FastAPI (Python 3.11+)
  - **Rationale**: Mandated by constitution. It's a high-performance Python framework for building APIs, with automatic interactive documentation.
- **Database (User Data)**: Neon Serverless Postgres
  - **Rationale**: Mandated by constitution. Provides a serverless, scalable Postgres database.
- **Vector Database (RAG)**: Qdrant Cloud
  - **Rationale**: Mandated by constitution. A cloud-native vector database for similarity search.
- **Authentication**: better-auth.com
  - **Rationale**: Mandated by constitution.
- **Deployment (Frontend)**: GitHub Pages
  - **Rationale**: Mandated by constitution. Simple, free hosting for static sites.
- **Deployment (Backend)**: Railway or Fly.io
  - **Rationale**: Mandated by constitution. Modern PaaS providers that simplify deployment.
