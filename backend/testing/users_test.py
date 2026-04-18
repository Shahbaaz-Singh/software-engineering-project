import os
import sys
import pytest
from werkzeug.security import generate_password_hash

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, BACKEND_DIR)

from app import app as flask_app
from models import db, User


# ── Helper for pretty output ────────────────────────────────────────────────

def print_test_case(name, url, method, payload, expected_status, response):
    print("\n==============================")
    print(f"TEST: {name}")
    print(f"Page being tested: {url}")

    print("Inputs:")
    print(f"  Request Method: {method}")
    if payload is not None:
        print(f"  JSON: {payload}")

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


def _create_user(app, email, password, role, is_freelancer=False, phone=None, skills=None):
    with app.app_context():
        user = User(
            name=email.split("@")[0].replace('.', ' ').title(),
            email=email,
            password=generate_password_hash(password),
            role=role,
            is_freelancer=is_freelancer,
            phone=phone,
            skills=skills,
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


def test_get_users_as_manager(client, app):
    _create_user(app, "ceo@test.com", "CeoPass123", "CEO")
    _create_user(app, "mgr@test.com", "MgrPass123", "Manager")
    _create_user(app, "emp@test.com", "EmpPass123", "Employee")
    _create_user(app, "free@test.com", "FreePass123", "Employee", is_freelancer=True)

    token = _login_user(client, "mgr@test.com", "MgrPass123")
    headers = {"Authorization": f"Bearer {token}"}
    url = "http://127.0.0.1:5000/api/users/"

    response = client.get("/api/users/", headers=headers)

    print_test_case("Get Users", url, "GET", None, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) == 4

    response_filtered = client.get("/api/users/?role=Employee", headers=headers)
    assert response_filtered.status_code == 200
    assert all(user["role"] == "Employee" for user in response_filtered.get_json())

    response_freelancer = client.get("/api/users/?is_freelancer=true", headers=headers)
    assert response_freelancer.status_code == 200
    assert all(user["is_freelancer"] is True for user in response_freelancer.get_json())


def test_get_team_as_ceo(client, app):
    _create_user(app, "ceo@test.com", "CeoPass123", "CEO")
    _create_user(app, "mgr@test.com", "MgrPass123", "Manager")
    _create_user(app, "emp@test.com", "EmpPass123", "Employee")
    _create_user(app, "client@test.com", "ClientPass123", "Client")
    _create_user(app, "free@test.com", "FreePass123", "Employee", is_freelancer=True)

    token = _login_user(client, "ceo@test.com", "CeoPass123")
    headers = {"Authorization": f"Bearer {token}"}
    url = "http://127.0.0.1:5000/api/users/team"

    response = client.get("/api/users/team", headers=headers)

    print_test_case("Get Team", url, "GET", None, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    assert all(user["role"] in ["CEO", "Manager", "Employee"] for user in data)
    assert all(user["is_freelancer"] is False for user in data)


def test_get_freelancers_as_manager(client, app):
    _create_user(app, "mgr@test.com", "MgrPass123", "Manager")
    _create_user(app, "free1@test.com", "FreePass123", "Employee", is_freelancer=True)
    _create_user(app, "free2@test.com", "FreePass123", "Employee", is_freelancer=True)
    _create_user(app, "emp@test.com", "EmpPass123", "Employee")

    token = _login_user(client, "mgr@test.com", "MgrPass123")
    headers = {"Authorization": f"Bearer {token}"}
    url = "http://127.0.0.1:5000/api/users/freelancers"

    response = client.get("/api/users/freelancers", headers=headers)

    print_test_case("Get Freelancers", url, "GET", None, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    assert len(data) == 2
    assert all(user["is_freelancer"] is True for user in data)


def test_get_clients_as_ceo(client, app):
    _create_user(app, "ceo@test.com", "CeoPass123", "CEO")
    _create_user(app, "client1@test.com", "ClientPass123", "Client")
    _create_user(app, "client2@test.com", "ClientPass123", "Client")
    _create_user(app, "emp@test.com", "EmpPass123", "Employee")

    token = _login_user(client, "ceo@test.com", "CeoPass123")
    headers = {"Authorization": f"Bearer {token}"}
    url = "http://127.0.0.1:5000/api/users/clients"

    response = client.get("/api/users/clients", headers=headers)

    print_test_case("Get Clients", url, "GET", None, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    assert len(data) == 2
    assert all(user["role"] == "Client" for user in data)


def test_get_user_self_and_forbidden_other(client, app):
    employee_id = _create_user(app, "employee@test.com", "EmpPass123", "Employee", phone="1234567890", skills="Python")
    other_id = _create_user(app, "other@test.com", "OtherPass123", "Employee")

    token = _login_user(client, "employee@test.com", "EmpPass123")
    headers = {"Authorization": f"Bearer {token}"}
    url_self = f"http://127.0.0.1:5000/api/users/{employee_id}"

    response_self = client.get(f"/api/users/{employee_id}", headers=headers)
    print_test_case("Get Current User", url_self, "GET", None, 200, response_self)
    assert response_self.status_code == 200
    assert response_self.get_json()["phone"] == "1234567890"

    url_forbidden = f"http://127.0.0.1:5000/api/users/{other_id}"
    response_forbidden = client.get(url_forbidden, headers=headers)
    print_test_case("Get Other User Forbidden", url_forbidden, "GET", None, 403, response_forbidden)
    assert response_forbidden.status_code == 403


def test_update_user_self(client, app):
    user_id = _create_user(app, "employee2@test.com", "EmpPass123", "Employee", phone="1111111111")
    token = _login_user(client, "employee2@test.com", "EmpPass123")
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"name": "Updated Employee", "phone": "2222222222", "skills": "Flask", "password": "NewPass123"}
    url = f"http://127.0.0.1:5000/api/users/{user_id}"

    response = client.put(url, json=payload, headers=headers)

    print_test_case("Update Current User", url, "PUT", payload, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    assert data["name"] == "Updated Employee"
    assert data["phone"] == "2222222222"

    new_token = _login_user(client, "employee2@test.com", "NewPass123")
    assert new_token is not None


def test_update_user_as_ceo(client, app):
    ceo_id = _create_user(app, "ceo2@test.com", "CeoPass123", "CEO")
    user_id = _create_user(app, "employee3@test.com", "EmpPass123", "Employee")
    token = _login_user(client, "ceo2@test.com", "CeoPass123")
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"role": "Manager", "is_freelancer": True}
    url = f"http://127.0.0.1:5000/api/users/{user_id}"

    response = client.put(url, json=payload, headers=headers)

    print_test_case("CEO Update User", url, "PUT", payload, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    assert data["role"] == "Manager"
    assert data["is_freelancer"] is True


def test_delete_user_as_ceo_and_cannot_delete_self(client, app):
    ceo_id = _create_user(app, "ceo3@test.com", "CeoPass123", "CEO")
    user_id = _create_user(app, "employee4@test.com", "EmpPass123", "Employee")
    token = _login_user(client, "ceo3@test.com", "CeoPass123")
    headers = {"Authorization": f"Bearer {token}"}
    url_delete = f"http://127.0.0.1:5000/api/users/{user_id}"

    response_delete = client.delete(url_delete, headers=headers)
    print_test_case("Delete User As CEO", url_delete, "DELETE", None, 200, response_delete)
    assert response_delete.status_code == 200
    assert response_delete.get_json()["message"] == "User deleted"

    url_self = f"http://127.0.0.1:5000/api/users/{ceo_id}"
    response_self = client.delete(url_self, headers=headers)
    print_test_case("Delete Self Forbidden", url_self, "DELETE", None, 400, response_self)
    assert response_self.status_code == 400
    assert response_self.get_json()["error"] == "Cannot delete yourself"
