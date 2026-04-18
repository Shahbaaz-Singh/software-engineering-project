import os
import sys
import pytest
from werkzeug.security import generate_password_hash

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, BACKEND_DIR)

from app import app as flask_app
from models import db, User, Project, Task, Comment


# ── Helper for pretty output ────────────────────────────────────────────────

def print_test_case(name, url, method, payload, expected_status, response):
    print("\n==============================")
    print(f"TEST: {name}")
    print(f"Page being tested: {url}")

    print("Inputs:")
    print(f"  Request Method: {method}")
    if payload is not None:
        print(f"  JSON / Form: {payload}")

    print("Expected Output:")
    print(f"  HTTP Status Code: {expected_status}")

    print("Actual Output:")
    print(f"  HTTP Status Code: {response.status_code}")
    print(f"  JSON: {response.get_json()}")

    if response.status_code == expected_status:
        print("Result: Success ✅")
    else:
        print("Result: Failed ❌")
    print("==============================\n")


@pytest.fixture(scope="function")
def app():
    flask_app.config.update({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "SQLALCHEMY_TRACK_MODIFICATIONS": False,
        "SECRET_KEY": "test-flask-secret",
    })

    with flask_app.app_context():
        db.create_all()
        yield flask_app
        db.session.remove()
        db.drop_all()


@pytest.fixture(scope="function")
def client(app):
    return app.test_client()


def _create_user(app, email="client@test.com", password="Password123", role="Client"):
    with app.app_context():
        user = User(
            name="Test User",
            email=email,
            password=generate_password_hash(password),
            role=role,
        )
        db.session.add(user)
        db.session.commit()
        return user.user_id


def _login_user(client, email, password):
    response = client.post(
        "/api/auth/login",
        json={"email": email, "password": password},
    )
    assert response.status_code == 200
    return response.get_json()["token"]


def _create_project(app, client_id, title="Client Project", manager_id=None, status="Todo", priority="Medium", budget=1000.0, deadline=None):
    with app.app_context():
        project = Project(
            title=title,
            description="Test project description",
            status=status,
            priority=priority,
            deadline=deadline,
            budget=budget,
            client_id=client_id,
            manager_id=manager_id,
        )
        db.session.add(project)
        db.session.commit()
        return project.project_id


def _create_task(app, project_id, assigned_to=None, title="Task A"):
    with app.app_context():
        task = Task(
            project_id=project_id,
            title=title,
            status="Todo",
            assigned_to=assigned_to,
        )
        db.session.add(task)
        db.session.commit()
        return task.task_id


def _create_comment(app, project_id, sender_id, message="Hello client"):
    with app.app_context():
        comment = Comment(
            project_id=project_id,
            sender_id=sender_id,
            message=message,
            is_internal=False,
        )
        db.session.add(comment)
        db.session.commit()
        return comment.comment_id


# ── Client route tests ───────────────────────────────────────────────────────

def test_get_my_projects(client, app):
    user_id = _create_user(app, email="client1@test.com", password="Pass123", role="Client")
    project_id = _create_project(app, user_id, title="My Client Project")
    token = _login_user(client, "client1@test.com", "Pass123")
    headers = {"Authorization": f"Bearer {token}"}
    url = "http://127.0.0.1:5000/api/clients/my-projects"

    response = client.get("/api/clients/my-projects", headers=headers)

    print_test_case("Get My Projects", url, "GET", None, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]["title"] == "My Client Project"


def test_request_project_with_description(client, app):
    _create_user(app, email="client2@test.com", password="Pass123", role="Client")
    token = _login_user(client, "client2@test.com", "Pass123")
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "title": "New Website",
        "description": "I need a small business website.",
        "priority": "High",
        "deadline": "2026-12-31",
        "budget": "12000"
    }
    url = "http://127.0.0.1:5000/api/clients/request-project"

    response = client.post("/api/clients/request-project", data=payload, headers=headers)

    print_test_case("Request Project With Description", url, "POST", payload, 201, response)

    assert response.status_code == 201
    data = response.get_json()
    assert data["message"] == "Project request submitted successfully!"
    assert data["project"]["title"] == "New Website"
    assert data["has_file"] is False
    assert data["sources_used"]["description"] == payload["description"]


def test_pending_requests(client, app):
    user_id = _create_user(app, email="client3@test.com", password="Pass123", role="Client")
    _create_project(app, user_id, title="Pending Request 1", manager_id=None)
    token = _login_user(client, "client3@test.com", "Pass123")
    headers = {"Authorization": f"Bearer {token}"}
    url = "http://127.0.0.1:5000/api/clients/pending-requests"

    response = client.get("/api/clients/pending-requests", headers=headers)

    print_test_case("Pending Requests", url, "GET", None, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) >= 1


def test_update_request(client, app):
    user_id = _create_user(app, email="client4@test.com", password="Pass123", role="Client")
    project_id = _create_project(app, user_id, title="Request To Update", manager_id=None)
    token = _login_user(client, "client4@test.com", "Pass123")
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"title": "Updated Request Title", "priority": "Low"}
    url = f"http://127.0.0.1:5000/api/clients/request/{project_id}"

    response = client.put(f"/api/clients/request/{project_id}", json=payload, headers=headers)

    print_test_case("Update Request", url, "PUT", payload, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    assert data["message"] == "Request updated successfully"
    assert data["project"]["title"] == "Updated Request Title"


def test_cancel_request(client, app):
    user_id = _create_user(app, email="client5@test.com", password="Pass123", role="Client")
    project_id = _create_project(app, user_id, title="Request To Cancel", manager_id=None)
    token = _login_user(client, "client5@test.com", "Pass123")
    headers = {"Authorization": f"Bearer {token}"}
    url = f"http://127.0.0.1:5000/api/clients/request/{project_id}"

    response = client.delete(f"/api/clients/request/{project_id}", headers=headers)

    print_test_case("Cancel Request", url, "DELETE", None, 200, response)

    assert response.status_code == 200
    assert response.get_json()["message"] == "Request cancelled successfully"


def test_get_project_details(client, app):
    user_id = _create_user(app, email="client6@test.com", password="Pass123", role="Client")
    project_id = _create_project(app, user_id, title="Details Project")
    token = _login_user(client, "client6@test.com", "Pass123")
    headers = {"Authorization": f"Bearer {token}"}
    url = f"http://127.0.0.1:5000/api/clients/project/{project_id}"

    response = client.get(f"/api/clients/project/{project_id}", headers=headers)

    print_test_case("Get Project Details", url, "GET", None, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    assert data["title"] == "Details Project"
    assert data["project_id"] == project_id


def test_get_project_tasks(client, app):
    user_id = _create_user(app, email="client7@test.com", password="Pass123", role="Client")
    project_id = _create_project(app, user_id, title="Task Project")
    _create_task(app, project_id, title="First Task")
    token = _login_user(client, "client7@test.com", "Pass123")
    headers = {"Authorization": f"Bearer {token}"}
    url = f"http://127.0.0.1:5000/api/clients/project/{project_id}/tasks"

    response = client.get(f"/api/clients/project/{project_id}/tasks", headers=headers)

    print_test_case("Get Project Tasks", url, "GET", None, 200, response)

    assert response.status_code == 200
    tasks = response.get_json()
    assert isinstance(tasks, list)
    assert len(tasks) == 1
    assert tasks[0]["title"] == "First Task"


def test_get_project_comments(client, app):
    user_id = _create_user(app, email="client8@test.com", password="Pass123", role="Client")
    project_id = _create_project(app, user_id, title="Comments Project")
    _create_comment(app, project_id, user_id, message="Client comment")
    token = _login_user(client, "client8@test.com", "Pass123")
    headers = {"Authorization": f"Bearer {token}"}
    url = f"http://127.0.0.1:5000/api/clients/project/{project_id}/comments"

    response = client.get(f"/api/clients/project/{project_id}/comments", headers=headers)

    print_test_case("Get Project Comments", url, "GET", None, 200, response)

    assert response.status_code == 200
    comments = response.get_json()
    assert isinstance(comments, list)
    assert len(comments) == 1
    assert comments[0]["message"] == "Client comment"


def test_add_comment(client, app):
    user_id = _create_user(app, email="client9@test.com", password="Pass123", role="Client")
    project_id = _create_project(app, user_id, title="Comment Add Project")
    token = _login_user(client, "client9@test.com", "Pass123")
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"message": "Please update this project."}
    url = f"http://127.0.0.1:5000/api/clients/project/{project_id}/comment"

    response = client.post(f"/api/clients/project/{project_id}/comment", json=payload, headers=headers)

    print_test_case("Add Project Comment", url, "POST", payload, 201, response)

    assert response.status_code == 201
    data = response.get_json()
    assert data["message"] == "Comment added successfully"
    assert data["comment"]["sender"]["role"] == "Client"


def test_dashboard_stats(client, app):
    user_id = _create_user(app, email="client10@test.com", password="Pass123", role="Client")
    _create_project(app, user_id, title="Pending One", manager_id=None, status="Todo", budget=1000)
    _create_project(app, user_id, title="In Progress One", manager_id=1, status="InProgress", budget=1800)
    _create_project(app, user_id, title="Completed One", manager_id=1, status="Completed", budget=3200)
    token = _login_user(client, "client10@test.com", "Pass123")
    headers = {"Authorization": f"Bearer {token}"}
    url = "http://127.0.0.1:5000/api/clients/dashboard-stats"

    response = client.get("/api/clients/dashboard-stats", headers=headers)

    print_test_case("Dashboard Stats", url, "GET", None, 200, response)

    assert response.status_code == 200
    stats = response.get_json()
    assert stats["total_projects"] == 3
    assert stats["pending_requests"] == 1
    assert stats["ongoing_projects"] == 1
    assert stats["completed_projects"] == 1
    assert stats["total_budget_spent"] == 6000.0
