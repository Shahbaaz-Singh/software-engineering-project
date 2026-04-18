"""
conftest.py – Shared fixtures for all pytest test modules.

Sets up:
  - An in-memory SQLite database (fresh for every test)
  - A Flask test client
  - Dummy users for every role  (CEO, Manager, Employee, Client)
  - A base project, task, and comments (public + internal)
  - Helper that returns a valid JWT Authorization header for any user
"""

import pytest
import sys
import os

# ── Make the backend package importable ──────────────────────────────────────
# Points at the backend/ directory (works whether conftest lives in
# backend/tests/ or a sibling tests/ folder next to backend/).
BACKEND_DIR = os.path.join(os.path.dirname(__file__), "..", "backend")
sys.path.insert(0, os.path.abspath(BACKEND_DIR))

from app import app as flask_app          # the Flask application factory
from models import db as _db, User, Project, Task, Comment
from werkzeug.security import generate_password_hash
from routes.auth import create_token


# ── App / DB fixtures ────────────────────────────────────────────────────────

@pytest.fixture(scope="function")
def app():
    """Return a Flask app configured for testing with an in-memory SQLite DB."""
    flask_app.config.update({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",   # never touches disk
        "SQLALCHEMY_TRACK_MODIFICATIONS": False,
        "JWT_SECRET_KEY": "test-secret-key",
        "SECRET_KEY": "test-flask-secret",
    })

    with flask_app.app_context():
        _db.drop_all()
        _db.create_all()          # create all tables fresh
        _seed_dummy_data()        # populate dummy users, project, task, comments
        yield flask_app
        _db.session.remove()
        _db.drop_all()            # clean slate after each test


@pytest.fixture(scope="function")
def client(app):
    """Return a Flask test client."""
    return app.test_client()


@pytest.fixture(scope="function")
def json_headers():
    return {"Content-Type": "application/json"}


# ── Dummy data seeder ────────────────────────────────────────────────────────

def _seed_dummy_data():
    """Insert one user per role, a base project, a task, and two comments."""

    # ── Users ────────────────────────────────────────────────────────────────
    ceo = User(
        name="Alice CEO",
        email="ceo@test.com",
        password=generate_password_hash("ceo_pass"),
        role="CEO",
    )
    manager = User(
        name="Bob Manager",
        email="manager@test.com",
        password=generate_password_hash("manager_pass"),
        role="Manager",
    )
    employee = User(
        name="Charlie Employee",
        email="employee@test.com",
        password=generate_password_hash("employee_pass"),
        role="Employee",
    )
    client_user = User(
        name="Diana Client",
        email="client@test.com",
        password=generate_password_hash("client_pass"),
        role="Client",
    )

    _db.session.add_all([ceo, manager, employee, client_user])
    _db.session.flush()   # get auto-increment IDs without committing yet

    # ── Base project (owned by client_user, managed by manager) ─────────────
    project = Project(
        title="Base Project",
        description="Seed project for tests",
        status="InProgress",
        priority="Medium",
        client_id=client_user.user_id,
        manager_id=manager.user_id,
    )
    _db.session.add(project)
    _db.session.flush()

    # ── Base task (inside base project, assigned to employee) ────────────────
    task = Task(
        project_id=project.project_id,
        title="Base Task",
        description="Seed task for tests",
        status="Todo",
        assigned_to=employee.user_id,
    )
    _db.session.add(task)

    # ── A public comment on the base project ─────────────────────────────────
    comment = Comment(
        project_id=project.project_id,
        sender_id=manager.user_id,
        message="Initial public comment",
        is_internal=False,
    )
    _db.session.add(comment)

    # ── An internal comment (should be hidden from client) ───────────────────
    internal_comment = Comment(
        project_id=project.project_id,
        sender_id=manager.user_id,
        message="Internal team note",
        is_internal=True,
    )
    _db.session.add(internal_comment)

    _db.session.commit()


# ── Token helpers ────────────────────────────────────────────────────────────

def _token_for(email: str) -> dict:
    """Return an Authorization header dict with a valid JWT for the given user."""
    user = User.query.filter_by(email=email).first()
    token = create_token(user)
    return {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}


@pytest.fixture(scope="function")
def auth_ceo(app):
    """JWT header for the CEO user."""
    with app.app_context():
        return _token_for("ceo@test.com")


@pytest.fixture(scope="function")
def auth_manager(app):
    """JWT header for the Manager user."""
    with app.app_context():
        return _token_for("manager@test.com")


@pytest.fixture(scope="function")
def auth_employee(app):
    """JWT header for the Employee user."""
    with app.app_context():
        return _token_for("employee@test.com")


@pytest.fixture(scope="function")
def auth_client(app):
    """JWT header for the Client user."""
    with app.app_context():
        return _token_for("client@test.com")


# ── Convenience ID fixtures ───────────────────────────────────────────────────

@pytest.fixture(scope="function")
def seed_ids(app):
    """Return a dict of the seeded IDs so tests can reference them."""
    with app.app_context():
        project = Project.query.first()
        task    = Task.query.first()
        ceo     = User.query.filter_by(email="ceo@test.com").first()
        manager = User.query.filter_by(email="manager@test.com").first()
        emp     = User.query.filter_by(email="employee@test.com").first()
        cli     = User.query.filter_by(email="client@test.com").first()
        return {
            "project_id": project.project_id,
            "task_id":    task.task_id,
            "ceo_id":     ceo.user_id,
            "manager_id": manager.user_id,
            "employee_id": emp.user_id,
            "client_id":  cli.user_id,
        }


# ── Test report hook ──────────────────────────────────────────────────────────

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_call(item):
    outcome = yield

    if "client" in item.fixturenames:
        response = getattr(item, "response", None)

        if response:
            print("\n--- TEST REPORT ---")
            print(f"Test: {item.name}")
            print("Actual Output:")
            print(f"  HTTP Status Code: {response.status_code}")
            try:
                print(f"  JSON: {response.get_json()}")
            except Exception:
                pass
            result = "Success" if response.status_code < 400 else "Failure"
            print(f"Result: {result}\n")