# Smart Task Management System — Architecture

> A full-stack web application built with React, Flask, SQLAlchemy, and SQLite.

---

## Table of Contents

- [System Overview](#system-overview)
- [Architecture Diagram (Mermaid)](#architecture-diagram)
- [Layer Breakdown](#layer-breakdown)
  - [Frontend — React](#frontend--react)
  - [Backend — Flask](#backend--flask)
  - [Database — SQLite](#database--sqlite)
- [Request / Response Flow](#request--response-flow)
- [API Endpoints](#api-endpoints)
- [Data Models](#data-models)
- [Validation — Marshmallow Schemas](#validation--marshmallow-schemas)
- [Testing Strategy](#testing-strategy)
- [Environment Configuration](#environment-configuration)
- [Tech Stack Summary](#tech-stack-summary)

---

## System Overview

The Smart Task Management System is a three-tier web application:

- **Frontend** — React SPA with component-based UI, local state management, and an API service layer
- **Backend** — Flask REST API with layered architecture (Routes → Schemas → Services → Models)
- **Database** — SQLite relational database accessed via SQLAlchemy ORM

---

## Architecture Diagram

```mermaid
flowchart TD
    User(["👤 User"])

    subgraph FE["Frontend — React"]
        direction TB
        Components["Components\nTaskList · TaskForm · Filters · CategoryManager"]
        State["State Management\nuseState / useEffect"]
        APILayer["API Service Layer\nfetch / HTTP calls"]
        Components --> State
        State --> APILayer
    end

    subgraph BE["Backend — Flask (Python)"]
        direction TB
        Routes["Routes\nAPI Endpoints"]
        Schemas["Schemas\nMarshmallow — Data Validation"]
        Services["Service Layer\nBusiness Logic"]
        Models["Models\nSQLAlchemy ORM"]
        Routes --> Schemas --> Services --> Models
    end

    subgraph DB["Database"]
        SQLite[("SQLite\nRelational Database")]
    end

    subgraph TEST["Testing"]
        Pytest["Pytest\nIn-memory SQLite DB"]
    end

    subgraph CONFIG["Config"]
        Env[".env\nEnvironment Variables"]
    end

    User -->|"User action"| FE
    APILayer -->|"REST API calls"| Routes
    Models -->|"DB queries"| SQLite
    SQLite -.->|"Query results"| Models
    BE -.->|"JSON response"| APILayer
    APILayer -.->|"Render UI"| User

    Pytest -. "mirrors" .-> BE
    Env -. "configures" .-> BE
```

---

## Layer Breakdown

### Frontend — React

The frontend is a single-page React application organized into four primary components, with state managed locally via hooks and HTTP calls abstracted into a dedicated service layer.

**Components**

| Component | Responsibility |
|---|---|
| `TaskList` | Renders all task rows; handles inline status toggling |
| `TaskForm` | Create and edit task form with field validation |
| `Filters` | Sort, filter by status/category, and keyword search |
| `CategoryManager` | Add, rename, and delete task categories |

**State Management**

- `useState` for local component state (form fields, UI toggles)
- `useEffect` for data fetching on mount and dependency changes
- State is lifted to parent components where multiple children share data

**API Service Layer**

A dedicated module (`src/services/api.js`) wraps all `fetch` calls, centralizing base URL configuration, request headers, and error handling. No component calls `fetch` directly.

```
src/
├── components/
│   ├── TaskList.jsx
│   ├── TaskForm.jsx
│   ├── Filters.jsx
│   └── CategoryManager.jsx
├── services/
│   └── api.js          ← all HTTP calls live here
├── hooks/
│   └── useTasks.js
└── App.jsx
```

---

### Backend — Flask

The backend follows a strict four-layer architecture. Each layer has a single responsibility; no layer is skipped.

```
app/
├── routes/             ← HTTP routing (layer 1)
├── schemas/            ← validation & serialization (layer 2)
├── services/           ← business logic (layer 3)
├── models/             ← ORM definitions (layer 4)
└── config.py
```

#### Layer 1 — Routes

Flask Blueprints define the REST endpoints. Routes do not contain business logic; they delegate immediately to the service layer after schema validation passes.

#### Layer 2 — Schemas (Marshmallow)

Marshmallow schemas validate incoming request payloads and serialize outgoing responses. Invalid data is rejected at this layer before touching the service or database.

#### Layer 3 — Service Layer

All business logic lives here: priority calculation, category assignment rules, status transition guards, and orchestration of multiple model calls.

#### Layer 4 — Models (SQLAlchemy ORM)

SQLAlchemy declarative models map Python classes to database tables. The service layer calls models directly; models never call services.

---

### Database — SQLite

SQLite is used as the relational database. SQLAlchemy abstracts all SQL generation, so the database backend can be swapped (e.g., PostgreSQL for production) by changing a single config value.

**Tables**

| Table | Key Columns |
|---|---|
| `tasks` | id, title, description, status, priority, due_date, category_id |
| `categories` | id, name |
| `users` *(optional)* | id, username, email |

---

## Request / Response Flow

```
User action (click / form submit)
    │
    ▼
React component triggers handler
    │
    ▼
API Service Layer  ──── REST API call (HTTP) ────►  Flask Routes
                                                          │
                                                    Marshmallow Schema
                                                    (validate / deserialize)
                                                          │
                                                    Service Layer
                                                    (business logic)
                                                          │
                                                    SQLAlchemy Models
                                                          │
                                                    SQLite Database
                                                          │
                                                    ◄─── query result ───
                                                          │
                                                    SQLAlchemy Models
                                                          │
                                                    Marshmallow Schema
                                                    (serialize to JSON)
                                                          │
◄──────────────────── JSON response ────────────── Flask Routes
    │
React state update → UI re-render
```

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/tasks` | List all tasks (supports filter/sort query params) |
| `POST` | `/api/tasks` | Create a new task |
| `GET` | `/api/tasks/:id` | Get a single task |
| `PUT` | `/api/tasks/:id` | Update a task |
| `DELETE` | `/api/tasks/:id` | Delete a task |
| `GET` | `/api/categories` | List all categories |
| `POST` | `/api/categories` | Create a category |
| `DELETE` | `/api/categories/:id` | Delete a category |

---

## Data Models

```python
# models/task.py
class Task(db.Model):
    id          = db.Column(db.Integer, primary_key=True)
    title       = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    status      = db.Column(db.String(20), default="pending")   # pending | in_progress | done
    priority    = db.Column(db.String(10), default="medium")    # low | medium | high
    due_date    = db.Column(db.DateTime)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)
    category_id = db.Column(db.Integer, db.ForeignKey("category.id"))

# models/category.py
class Category(db.Model):
    id    = db.Column(db.Integer, primary_key=True)
    name  = db.Column(db.String(100), unique=True, nullable=False)
    tasks = db.relationship("Task", backref="category", lazy=True)
```

---

## Validation — Marshmallow Schemas

```python
# schemas/task_schema.py
class TaskSchema(ma.Schema):
    id          = fields.Int(dump_only=True)
    title       = fields.Str(required=True, validate=validate.Length(min=1, max=200))
    description = fields.Str(load_default="")
    status      = fields.Str(validate=validate.OneOf(["pending", "in_progress", "done"]))
    priority    = fields.Str(validate=validate.OneOf(["low", "medium", "high"]))
    due_date    = fields.DateTime(allow_none=True)
    category_id = fields.Int(allow_none=True)

task_schema  = TaskSchema()
tasks_schema = TaskSchema(many=True)
```

---

## Testing Strategy

Tests use **Pytest** with an in-memory SQLite database so they run fast and leave no state between runs.

```
tests/
├── conftest.py         ← app fixture, in-memory DB setup
├── test_tasks.py       ← CRUD + business logic tests
├── test_categories.py
└── test_schemas.py     ← validation edge cases
```

**`conftest.py` pattern**

```python
@pytest.fixture
def app():
    app = create_app({"TESTING": True, "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"})
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()
```

Run tests with:

```bash
pytest tests/ -v
```

---

## Environment Configuration

```ini
# .env
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///tasks.db
CORS_ORIGINS=http://localhost:3000
DEBUG=true
```

Loaded via `python-dotenv` in `config.py`:

```python
from dotenv import load_dotenv
load_dotenv()

class Config:
    SECRET_KEY      = os.getenv("SECRET_KEY", "dev")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///tasks.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
```

---

## Tech Stack Summary

| Layer | Technology | Purpose |
|---|---|---|
| Frontend | React 18 | Component-based UI |
| State | useState / useEffect | Local state management |
| HTTP | fetch API | REST calls to backend |
| Backend | Flask (Python) | REST API server |
| Validation | Marshmallow | Schema validation & serialization |
| ORM | SQLAlchemy | Database abstraction |
| Database | SQLite | Relational data storage |
| Testing | Pytest | Unit & integration tests |
| Config | python-dotenv | Environment variable management |

---

*Generated for Smart Task Management System — Full Stack Architecture*
