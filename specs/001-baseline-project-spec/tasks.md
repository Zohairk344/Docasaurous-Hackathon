# Tasks: Physical AI & Humanoid Robotics Textbook Platform

**Input**: Design documents from `specs/001-baseline-project-spec/`
**Prerequisites**: spec.md, plan.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure.

- [x] T001 Create root project structure: `frontend/`, `backend/`, `docs/` directories.
- [x] T002 [P] Initialize Docusaurus v3 project in `frontend/`.
- [x] T003 [P] Initialize FastAPI project in `backend/` with Python 3.11+.
- [x] T004 [P] Configure linting (ESLint/Prettier) for the `frontend/` project.
- [x] T005 [P] Configure linting (Ruff/Black) for the `backend/` project.
- [x] T006 [P] Set up `.env` file management in `backend/` for environment variables.
- [x] T007 [P] Create initial directory structure for backend: `api/`, `core/`, `models/`, `services/`, `tests/` inside `backend/src/`.
- [x] T008 [P] Create initial directory structure for frontend: `components/`, `pages/`, `services/`, `styles/` inside `frontend/src`.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented.

- [x] T009 Set up Neon Serverless Postgres database and obtain connection string.
- [x] T010 Set up Qdrant Cloud free tier and obtain API key and URL.
- [x] T011 Set up `better-auth.com` application and obtain credentials.
- [x] T012 Set up OpenAI API key.
- [x] T013 [P] Implement base Pydantic models for API request/response in `backend/src/models/`.
- [x] T014 [P] Configure global CORS middleware in `backend/src/main.py`.
- [x] T015 [P] Implement core error handling and logging middleware in `backend/src/core/`.
- [x] T016 Configure database connection and session management in `backend/src/core/db.py`.
- [x] T017 Define base schema for `UserProfile` in `backend/src/models/user.py`.

---

## Phase 3: User Story 1 - Onboarding and Personalization (Priority: P1) 🎯 MVP

**Goal**: A new user can sign up, complete a questionnaire, and view personalized content.
**Independent Test**: A new user can complete the entire flow from signup to viewing a chapter with "Beginner" level content.

### Implementation for User Story 1
- [x] T018 [P] [US1] Create a React component for the personalization questionnaire in `frontend/src/components/Onboarding/Questionnaire.tsx`.
- [x] T019 [P] [US1] Implement state management for the questionnaire in the frontend.
- [x] T020 [US1] Create a backend endpoint `POST /api/v1/users/profile` to save questionnaire data to the Neon DB in `backend/src/api/v1/users.py`.
- [x] T021 [US1] Implement the frontend logic to submit the questionnaire to the backend API.
- [x] T022 [P] [US1] Create a placeholder React component for the Docusaurus "Sign Up" button in `frontend/src/theme/Navbar/`.
- [x] T023 [US1] Integrate `better-auth.com` signup/signin flow into the Docusaurus frontend.
- [x] T024 [P] [US1] Create a Pydantic model for the `UserProfile` questionnaire data in `backend/src/models/user.py`.
- [x] T025 [P] [US1] Create a React component for the personalization toggle button in `frontend/src/components/Chapter/PersonalizationToggle.tsx`.
- [x] T026 [US1] Create a backend endpoint `GET /api/v1/chapters/{chapter_id}/personalize` that rewrites content in `backend/src/api/v1/chapters.py`.
- [x] T027 [US1] Implement the OpenAI API call within the personalization endpoint to rewrite content.
- [x] T028 [US1] Implement caching for the personalization endpoint results.
- [x] T029 [US1] Implement frontend logic to call the personalization API and render the result.

---

## Phase 4: User Story 2 - Interactive Learning with AI Assistance (Priority: P1)

**Goal**: A user can ask questions about the textbook content and get AI-generated answers.
**Independent Test**: A user can use the chatbot and the "select-to-ask" feature and receive a valid, context-aware response.

### Implementation for User Story 2
- [x] T030 [P] [US2] Create the standalone RAG ingestion script `backend/scripts/ingest.py` to parse, chunk, and embed all markdown docs.
- [ ] T031 [US2] Run the ingestion script to populate the Qdrant vector database. (SKIPPED - manual prerequisite unconfirmed)
- [x] T032 [P] [US2] Create a React component for the global chatbot widget in `frontend/src/components/Chat/ChatWidget.tsx`.
- [x] T033 [US2] Create the backend endpoint `POST /api/v1/rag/ask` for general RAG queries in `backend/src/api/v1/rag.py`.
- [x] T034 [US2] Implement the Qdrant similarity search and OpenAI context assembly logic in the `/ask` endpoint.
- [x] T035 [US2] Connect the frontend chatbot widget to the `/ask` endpoint.
- [x] T036 [P] [US2] Implement the frontend "select-to-ask" feature, showing a popup on text selection.
- [x] T037 [US2] Create the backend endpoint `POST /api/v1/rag/ask-selection` in `backend/src/api/v1/rag.py`.
- [x] T038 [US2] Implement the frontend logic for the "Ask AI About This Section" button.

---

## Phase 5: User Story 3 - Language Accessibility (Priority: P2)

**Goal**: A user can read the textbook content in Urdu.
**Independent Test**: A user can successfully toggle a chapter's content between English and Urdu.

### Implementation for User Story 3
- [x] T039 [P] [US3] Create a React component for the "Translate to Urdu" button in `frontend/src/components/Chapter/TranslateButton.tsx`.
- [x] T040 [US3] Create the backend endpoint `GET /api/v1/chapters/{chapter_id}/translate` in `backend/src/api/v1/chapters.py`.
- [x] T041 [US3] Implement the translation API call (using an appropriate service via OpenAI or other) in the translation endpoint.
- [x] T042 [US3] Implement logic to ensure code blocks are not translated.
- [x] T043 [US3] Implement caching for the translation endpoint results.
- [x] T044 [US3] Connect the frontend translation button to the backend API and render the results.

---

## Phase 6: Book Content Creation

**Purpose**: Writing the actual textbook content. These tasks are parallelizable.

- [x] T045 [P] Write Chapter for Module 1: Robotic Nervous System (ROS 2) in `docs/module1-ros2/`.
- [x] T046 [P] Write Chapter for Module 2: Digital Twin (Gazebo & Unity) in `docs/module2-digital-twin/`.
- [x] T047 [P] Write Chapter for Module 3: NVIDIA Isaac Platform in `docs/module3-isaac/`.
- [x] T048 [P] Write Chapter for Module 4: Vision-Language-Action in `docs/module4-vla/`.
- [x] T049 [P] Write Chapter for Hardware: Digital Twin Workstation in `docs/hardware/workstation.md`.
- [x] T050 [P] Write Chapter for Hardware: Jetson Orin Nano/NX in `docs/hardware/jetson.md`.
- [x] T051 [P] Write Chapter for Hardware: RealSense Cameras in `docs/hardware/realsense.md`.
- [x] T052 [P] Create all specified assignments, quizzes, and mini-projects and add them to the relevant chapters.

---

## Phase 7: Deployment & CI/CD

**Purpose**: Setting up automated deployment pipelines.

- [x] T053 Create a GitHub Actions workflow for the frontend in `.github/workflows/deploy-frontend.yml`.
- [x] T054 Configure the workflow to build the Docusaurus site and deploy to GitHub Pages.
- [x] T055 Configure the correct `baseUrl` in `frontend/docusaurus.config.js` for GitHub Pages.
- [ ] T056 Create a Railway project for the backend.
- [ ] T057 Configure environment variables for the Railway production environment (for OpenAI, Qdrant, Neon, better-auth).
- [ ] T058 Create a `Dockerfile` for the backend application.
- [ ] T059 Set up a GitHub Actions workflow in `.github/workflows/deploy-backend.yml` to build and deploy the backend image to Railway.

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final improvements and validation.

- [ ] T060 [P] Perform a full QA pass on the integrated platform.
- [ ] T061 [P] Review and improve UI/UX styling for all new components.
- [ ] T062 [P] Add comprehensive integration tests for the backend APIs in `backend/tests/integration/`.
- [ ] T063 [P] Add unit tests for critical business logic in `backend/tests/unit/`.
- [ ] T064 [P] Add component tests for the frontend React components in `frontend/src/components/`.
- [ ] T065 Perform a security review of the backend API and dependencies.
- [ ] T066 Validate that all deployment instructions in the documentation are accurate.
- [ ] T067 Run a final check against all requirements in the constitution and `spec.md`.