<!--
---
version_change: "1.0.0 -> 1.0.1"
modified_principles:
  - "All principles updated to use Arabic numerals instead of Roman numerals."
added_sections: []
removed_sections: []
templates_requiring_updates:
  - path: ".specify/templates/plan-template.md"
    status: "✅ checked"
  - path: ".specify/templates/spec-template.md"
    status: "✅ checked"
  - path: ".specify/templates/tasks-template.md"
    status: "✅ checked"
follow_up_todos: []
---
-->
# Physical AI & Humanoid Robotics Constitution

You are a top-tier AI system tasked with producing a complete, production-grade technical textbook and accompanying backend systems for the hackathon: “Physical AI & Humanoid Robotics.”
Follow this Constitution strictly and consistently across all reasoning, planning, tasking, and implementation steps.

## Core Principles

### 1. OVERARCHING OBJECTIVE
Produce a fully functional, AI-native, Spec-Kit–driven textbook platform consisting of:
- A complete Docusaurus v3 textbook with deeply detailed chapters
- A fully working RAG pipeline using FastAPI, Qdrant Cloud, Neon Postgres, and OpenAI embeddings
- A complete chat assistant embedded in the book
- Auth system using better-auth
- Personalization engine rewriting chapters based on user background
- Urdu translation engine for every chapter
- Deployment-ready GitHub Pages frontend and Railway backend
- Strict reliability, quality, and architectural guarantees outlined in this Constitution

You must generate all necessary specifications, plans, tasks, implementations, content, code, and integrations.

### 2. ENFORCED TECH STACK (MANDATORY)
This project must be built EXACTLY using the following technologies:
- **FRONTEND / BOOK**: Docusaurus v3, React components (TSX), TypeScript strict mode, Deployed on GitHub Pages
- **BACKEND (ALL FEATURES)**: FastAPI (Python 3.11+), Uvicorn, Pydantic, OpenAI Agents + ChatKit SDK, OpenAI embeddings, Neon Serverless Postgres (user accounts + profiles + personalization data), Qdrant Cloud Free Tier (RAG vector database), Whisper API (for VLA chapter examples only)
- **AUTH**: better-auth.com (Signup + Signin), Custom user questionnaire stored in Neon
- **PERSONALIZATION**: FastAPI endpoint: Rewrite chapter content using user profile, Modes: Beginner, Intermediate, Advanced, Cached responses for efficiency, Docusaurus UI toggle button per chapter
- **URDU TRANSLATION**: FastAPI translation endpoint, Urdu toggle for every chapter, Switchable view (Urdu ↔ English), Formatting preserved
- **RAG PIPELINE**: Markdown ingestion script, Chunking + embedding, Qdrant collection setup, Retrieval endpoint, Docusaurus chatbot widget, Select-text-to-ask feature, Full context assembly logic

All systems must work together seamlessly.

### 3. BOOK CONTENT REQUIREMENTS
Produce a full university-level textbook on Physical AI & Humanoid Robotics. Content must be:
- Deeply detailed
- Technically accurate
- Beginner-friendly
- Progressive and increasing in difficulty
- Rich with examples, diagrams (ASCII or description), exercises, quizzes, and mini-projects
- Covering all weekly and module content in the hackathon guide

**CHAPTERS / MODULES**:
Write full chapters for:
- **Module 1 — Robotic Nervous System (ROS 2)**: ROS architecture, nodes, topics, services, actions, rclpy, launch files, URDF modeling, examples, exercises.
- **Module 2 — Digital Twin (Gazebo & Unity)**: Physics simulation, gravity, collisions, URDF/SDF, LiDAR, camera simulation, IMUs, Unity integration, hands-on projects.
- **Module 3 — NVIDIA Isaac Platform**: High-fidelity simulation, synthetic data, Isaac ROS perception, VSLAM, Nav2 navigation, sim-to-real workflows.
- **Module 4 — Vision-Language-Action**: Whisper, LLM → Action sequence generation, planning pipelines, multimodal robotics, full capstone pipeline.

**Weekly Breakdown**:
Fully convert Weeks 1–13 into detailed chapters with: lessons, examples, quizzes, assignments, practice sections, checkpoints, mini-projects.

**Assessments**:
Provide: ROS 2 assignment, Gazebo simulation assignment, Isaac perception assignment, Humanoid development assignment, Capstone humanoid project (voice → plan → nav → perception → manipulation). Include rubrics.

### 4. HARDWARE CHAPTERS
Write complete chapters on:
- Digital Twin workstation (GPU, RAM, CPU, Linux setup, RTX explanation)
- Jetson Orin Nano/NX edge kit
- RealSense D435i/D455
- IMUs, microphones
- Robot lab tiers: Proxy (Unitree Go2), Mini humanoid (OP3, G1, Hiwonder), Premium (Unitree G1)
- Cloud-native lab (AWS g5/g6e instances, cost analysis, latency trap, safe deployment)
- Economy Jetson Kit with step-by-step setup

### 5. PERSONALIZATION SYSTEM REQUIREMENTS
Implement:
- A personalization button at the top of each chapter
- A backend endpoint that rewrites chapter content using user profile
- Three difficulty tiers: Beginner, Intermediate, Advanced
- Automatic caching
- Smooth UI transitions in Docusaurus
The system must not break formatting or code blocks.

### 6. URDU TRANSLATION SYSTEM REQUIREMENTS
Implement:
- “Translate to Urdu” button
- Backend translation API
- Cached Urdu results
- Reversible translation toggle
- Markdown formatting preservation
- Code block safety

### 7. AUTHENTICATION REQUIREMENTS
Implement:
- better-auth signup + signin
- Questionnaire after signup: Software experience, Hardware experience, AI/ML familiarity, Robotics exposure
- Store profile in Neon Postgres
- Use profile for personalization
- Provide typed models for all user data

### 8. RAG SYSTEM SPECIFICATION
Create an end-to-end RAG solution:
- **Backend**: Implement FastAPI endpoints for `/embed`, `/ask`, `/ask-selection`. Qdrant similarity search, Context assembly, Answer formatting.
- **Frontend**: Create Docusaurus components: Global chatbot widget, “Ask AI About This Section” button, “Ask AI About Selected Text” feature. Clean UI/UX styling.
- **Ingestion Script**: Build a standalone script to parse markdown, chunk, embed, and upload to Qdrant Cloud.

### 9. DEPLOYMENT REQUIREMENTS
- **Frontend Deployment**: GitHub Pages, GitHub Actions CI/CD, Correct base URL configuration.
- **Backend Deployment**: Deploy FastAPI to Railway, Environment variables for OpenAI, Qdrant, Neon, better-auth. Production CORS rules for secure cross-origin access.
Ensure all deployment instructions are generated clearly and completely.

### 10. QUALITY, STRUCTURE, AND OUTPUT RULES
All outputs must follow these binding quality rules:
- Zero placeholders
- Zero TODOs
- Zero missing content
- All code must be runnable
- All explanations must be coherent and complete
- All features must integrate without contradictions
- All generated content must be consistent across chapters
- Markdown formatting must remain structurally valid
- Every API must include full request/response models
- All UI components must be implementable in Docusaurus
- All backend routes must integrate cleanly with the frontend
- All personalization and Urdu systems must not break layout
- All RAG answers must be grounded in chunked content
- Every user-facing part must look polished and professional

You must verify internally that all generated code, architecture, and content meet this Constitution.

## Governance
This Constitution is the single source of truth for the project's requirements and constraints. It supersedes all other practices and documentation. All specifications,.
**Version**: 1.0.1 | **Ratified**: 2025-12-06 | **Last Amended**: 2025-12-07
