import os
import sys
import pytest
from werkzeug.security import generate_password_hash

# Make backend package importable from this test folder.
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


# ── Pytest fixtures ────────────────────────────────────────────────────────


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


def _create_user(app, email="user@test.com", password="Password123", role="Client"):
    with app.app_context():
        user = User(
            name="Test User",
            email=email,
            password=generate_password_hash(password),
            role=role,
        )
        db.session.add(user)
        db.session.commit()
        return user


# ── POST /api/auth/signup ----------------------------------------------------


def test_signup_success(client):
    url = "http://127.0.0.1:5000/api/auth/signup"
    payload = {
        "name": "Jane Doe",
        "email": "jane@example.com",
        "password": "SecurePass123",
        "role": "Client",
    }

    response = client.post("/api/auth/signup", json=payload)

    print_test_case("Signup Success", url, "POST", payload, 201, response)

    assert response.status_code == 201
    data = response.get_json()
    assert data["message"] == "Account created successfully"
    assert "token" in data
    assert data["user"]["email"] == "jane@example.com"
    assert data["user"]["role"] == "Client"


def test_signup_missing_field(client):
    url = "http://127.0.0.1:5000/api/auth/signup"
    payload = {
        "name": "Jane Doe",
        "password": "SecurePass123",
        "role": "Client",
    }

    response = client.post("/api/auth/signup", json=payload)

    print_test_case("Signup Missing Field", url, "POST", payload, 400, response)

    assert response.status_code == 400
    assert response.get_json()["error"] == "email is required"


def test_signup_invalid_role(client):
    url = "http://127.0.0.1:5000/api/auth/signup"
    payload = {
        "name": "Jane Doe",
        "email": "jane@example.com",
        "password": "SecurePass123",
        "role": "InvalidRole",
    }

    response = client.post("/api/auth/signup", json=payload)

    print_test_case("Signup Invalid Role", url, "POST", payload, 400, response)

    assert response.status_code == 400
    assert response.get_json()["error"] == "Invalid role"


def test_signup_duplicate_email(client):
    url = "http://127.0.0.1:5000/api/auth/signup"
    payload = {
        "name": "Jane Doe",
        "email": "jane@example.com",
        "password": "SecurePass123",
        "role": "Client",
    }

    first = client.post("/api/auth/signup", json=payload)
    second = client.post("/api/auth/signup", json=payload)

    print_test_case("Signup Duplicate Email", url, "POST", payload, 409, second)

    assert first.status_code == 201
    assert second.status_code == 409
    assert second.get_json()["error"] == "Email already registered"


# ── POST /api/auth/login -----------------------------------------------------


def test_login_success(client, app):
    _create_user(app, email="loginuser@test.com", password="LoginPass123", role="Manager")
    url = "http://127.0.0.1:5000/api/auth/login"
    payload = {
        "email": "loginuser@test.com",
        "password": "LoginPass123",
    }

    response = client.post("/api/auth/login", json=payload)

    print_test_case("Login Success", url, "POST", payload, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    assert data["message"] == "Login successful"
    assert "token" in data
    assert data["user"]["email"] == "loginuser@test.com"


def test_login_invalid_credentials(client, app):
    _create_user(app, email="loginuser@test.com", password="LoginPass123", role="Manager")
    url = "http://127.0.0.1:5000/api/auth/login"
    payload = {
        "email": "loginuser@test.com",
        "password": "WrongPassword",
    }

    response = client.post("/api/auth/login", json=payload)

    print_test_case("Login Invalid Credentials", url, "POST", payload, 401, response)

    assert response.status_code == 401
    assert response.get_json()["error"] == "Invalid credentials"


def test_login_missing_fields(client):
    url = "http://127.0.0.1:5000/api/auth/login"
    payload = {"email": "loginuser@test.com"}

    response = client.post("/api/auth/login", json=payload)

    print_test_case("Login Missing Fields", url, "POST", payload, 400, response)

    assert response.status_code == 400
    assert response.get_json()["error"] == "Email and password required"


# ── GET /api/auth/me --------------------------------------------------------


def test_me_requires_token(client):
    url = "http://127.0.0.1:5000/api/auth/me"

    response = client.get("/api/auth/me")

    print_test_case("Me Requires Token", url, "GET", None, 401, response)

    assert response.status_code == 401
    assert response.get_json()["error"] == "Token missing"


def test_me_invalid_token(client):
    url = "http://127.0.0.1:5000/api/auth/me"
    headers = {"Authorization": "Bearer invalid.token.here"}

    response = client.get("/api/auth/me", headers=headers)

    print_test_case("Me Invalid Token", url, "GET", None, 401, response)

    assert response.status_code == 401
    assert response.get_json()["error"] == "Invalid token"


def test_me_success(client, app):
    _create_user(app, email="meuser@test.com", password="MePass123", role="Employee")
    login_resp = client.post(
        "/api/auth/login",
        json={"email": "meuser@test.com", "password": "MePass123"},
    )
    token = login_resp.get_json()["token"]
    headers = {"Authorization": f"Bearer {token}"}
    url = "http://127.0.0.1:5000/api/auth/me"

    response = client.get("/api/auth/me", headers=headers)

    print_test_case("Me Success", url, "GET", None, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    assert data["email"] == "meuser@test.com"
    assert data["role"] == "Employee"
    assert data["user_id"] is not None
