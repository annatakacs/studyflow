# Studyflow – Project Plan

## Purpose

Studyflow is a web application where registered students plan, measure and track the time they spend studying. Students create subjects (tantárgy), run a Pomodoro-style timer for each subject, and each completed study cycle is saved automatically. Students can then request daily and weekly statistics broken down by subject.

Why: students who get no feedback on their progress lose motivation and postpone studying. Accurate per-subject statistics give that feedback.

## Functional requirements

- **Registration (regisztráció):** only registered students can use the application.
- **Login (bejelentkezés):** students log in securely and reach only their own area.
- **Subject management:** students create subjects. Each subject has a Pomodoro timer (countdown) that records study time. Every completed cycle is saved automatically.
- **Statistics:** students can request daily and weekly statistics per subject at any time.

## Non-functional requirements

- **Authentication:** only registered students can log in.
- **Authorization:** each student can access only their own data. The backend enforces this on every query.
- **Performance:** the web app handles multiple user requests concurrently.

## Implementation plan

1. Create the GitHub repository.
2. GitHub Actions CI pipelines for code quality checks and security vulnerability scanning.
3. Create and configure a PostgreSQL database.
4. Backend API in Python with FastAPI:
   - subject management
   - study sessions (create and manage)
   - timer
   - study statistics (calculation and retrieval)
   - user authentication
   - authorization (per-user access control)
5. Frontend microservice in React.
6. Docker images for the frontend and the backend.
7. Extend the CI pipeline to build the Docker images automatically.
8. Docker Compose file to start and manage the frontend, backend and PostgreSQL together.

## Repository layout (backend)

```
studyflow/
├── docs/
│   └── PLAN.md          # this file
└── backend/
    ├── main.py          # FastAPI app, router registration
    ├── dependencies.py  # shared dependencies (Depends), e.g. current user
    ├── routers/         # one module per resource (subjects, users, sessions, stats)
    ├── pyproject.toml   # managed with uv
    └── uv.lock
```

Planned as the app grows: Pydantic schemas in `app/schemas.py` (the learning notes mention this layout; adjust when the schemas are added).

## Domain model (draft, to be confirmed)

| Entity | Key fields | Notes |
|---|---|---|
| User | id, email, hashed password | owns subjects and sessions |
| Subject | id, owner (user), name | deleting a subject must be decided: cascade-delete its sessions or block the delete |
| StudySession | id, owner (user), subject, start time, end time, duration | saved automatically when a timer cycle completes |

Design rules:
- Every subject and session belongs to exactly one user. Every query filters by the current user's id.
- Statistics (daily and weekly, per subject) are aggregations over sessions. They are computed in the database once PostgreSQL is in place.

### Open decisions

- Does the server run the timer, or does the client report finished sessions? The choice determines which endpoints are needed.
- What happens to a subject's sessions when the subject is deleted?

## Learning roadmap (backend)

Used to sequence the work while learning Python and FastAPI.

1. Path and query parameters, returning JSON
2. Pydantic request/response models and validation errors
3. CRUD over an in-memory list, with status codes and `HTTPException`
4. Dependency injection (`Depends`)
5. A real database (SQLModel or SQLAlchemy), with migrations
6. Authentication (OAuth2 password flow and JWT)
7. Testing with `TestClient`, fixtures, dependency overrides
8. Async, background tasks, Docker

## Status

- Backend: `main.py` has a root route. A `routers/subjects.py` module has been started. `routers/users.py` and `dependencies.py` exist but are empty.
- Frontend: not started.
- CI, Docker, Docker Compose: not started.
- PostgreSQL: not started.
