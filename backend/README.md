# Backend — Project Manager API

Flask + SQLAlchemy REST API for the Project Manager application.

---

## Tech Stack

- **Python** with **Flask**
- **SQLAlchemy** via Flask-SQLAlchemy
- **SQLite** (dev) — swap `DATABASE_URL` env var for PostgreSQL in prod
- **JWT** via PyJWT for authentication
- **flask-cors** for frontend communication

---

## Project Structure

```
backend/
├── app.py          # App factory, blueprint registration
├── config.py       # Config class (reads env vars)
├── models.py       # SQLAlchemy models (User, Project, Task, Comment)
└── routes/
    ├── __init__.py
    ├── auth.py     # /api/auth — signup, login, me
    ├── projects.py # /api/projects — CRUD + tasks + comments + stats
    ├── tasks.py    # /api/tasks — CRUD + status patch
    ├── users.py    # /api/users — team, clients, freelancers
    └── comments.py # /api/comments — create, read, delete
```

---

## Setup

```bash
# 1. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# 2. Install dependencies
pip install flask flask-sqlalchemy flask-cors PyJWT werkzeug

# 3. Run the server
python app.py
```

Server runs at `http://localhost:5000`

---

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | `sqlite:///project_manager.db` | Database connection string |
| `JWT_SECRET_KEY` | `dev-secret-change-in-production` | Secret for signing JWT tokens |
| `SECRET_KEY` | `dev-flask-secret` | Flask session secret |

---

## Authentication

All protected routes require a Bearer token in the `Authorization` header:

```
Authorization: Bearer <token>
```

Tokens are returned from `/api/auth/login` and `/api/auth/signup`. They expire after **7 days**.

### Roles & Permissions

| Role | Permissions |
|------|------------|
| **CEO** | Full access to everything |
| **Manager** | Create/edit projects & tasks, manage users |
| **Employee** | View assigned projects, update own task status |
| **Client** | View own projects, public comments only |

---

## API Reference

### Auth — `/api/auth`

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/auth/signup` | Register new user |
| POST | `/api/auth/login` | Login, returns JWT token |
| GET | `/api/auth/me` | Get current user profile |

**Signup / Login body:**
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "secret123",
  "role": "Manager"
}
```

---

### Projects — `/api/projects`

| Method | Endpoint | Roles | Description |
|--------|----------|-------|-------------|
| GET | `/api/projects/` | All | List projects (Employee sees only assigned) |
| POST | `/api/projects/` | CEO, Manager | Create project |
| GET | `/api/projects/:id` | All | Get single project |
| PUT | `/api/projects/:id` | CEO, Manager | Update project |
| DELETE | `/api/projects/:id` | CEO, Manager | Delete project |
| GET | `/api/projects/:id/tasks` | All | Get tasks for a project |
| GET | `/api/projects/:id/comments` | All | Get comments (Client sees public only) |
| GET | `/api/projects/stats/overview` | All | Dashboard counts by status |

**Query params for GET `/api/projects/`:**
- `?status=InProgress`
- `?priority=High`
- `?manager_id=3`

---

### Tasks — `/api/tasks`

| Method | Endpoint | Roles | Description |
|--------|----------|-------|-------------|
| POST | `/api/tasks/` | CEO, Manager | Create task |
| GET | `/api/tasks/:id` | All | Get single task |
| PUT | `/api/tasks/:id` | CEO, Manager, Employee* | Update task |
| DELETE | `/api/tasks/:id` | CEO, Manager | Delete task |
| PATCH | `/api/tasks/:id/status` | All | Quick status update |

*Employee can only update status on tasks assigned to them.

**Valid task statuses:** `Todo`, `InProgress`, `Blocked`, `Review`, `Done`

---

### Users — `/api/users`

| Method | Endpoint | Roles | Description |
|--------|----------|-------|-------------|
| GET | `/api/users/` | CEO, Manager | List all users (filterable) |
| GET | `/api/users/team` | CEO, Manager | Internal team only (no clients/freelancers) |
| GET | `/api/users/freelancers` | CEO, Manager | All freelancers |
| GET | `/api/users/clients` | CEO, Manager | All clients |
| GET | `/api/users/:id` | Self or CEO/Manager | Get user profile |
| PUT | `/api/users/:id` | Self or CEO* | Update user |
| DELETE | `/api/users/:id` | CEO | Delete user |

*Only CEO can change role or freelancer status.

**Query params for GET `/api/users/`:**
- `?role=Employee`
- `?is_freelancer=true`

---

### Comments — `/api/comments`

| Method | Endpoint | Roles | Description |
|--------|----------|-------|-------------|
| POST | `/api/comments/` | All | Add comment to project/task |
| GET | `/api/comments/project/:id` | All | Get project comments |
| GET | `/api/comments/task/:id` | All | Get task comments |
| DELETE | `/api/comments/:id` | Sender or CEO/Manager | Delete comment |

**Comment body:**
```json
{
  "project_id": 1,
  "task_id": 5,
  "message": "This is done.",
  "is_internal": true
}
```

`task_id` is optional. `is_internal: true` hides comment from Clients.

---

## Database Models

### User
`user_id`, `name`, `email`, `password`, `role`, `is_freelancer`, `skills`, `phone`, `created_at`

### Project
`project_id`, `title`, `description`, `status`, `priority`, `deadline`, `budget`, `ai_summary`, `file_path`, `client_id`, `manager_id`, `created_at`, `completed_at`

### Task
`task_id`, `project_id`, `title`, `description`, `status`, `assigned_to`, `hours`, `due_date`, `created_at`

### Comment
`comment_id`, `project_id`, `task_id`, `sender_id`, `message`, `is_internal`, `created_at`
