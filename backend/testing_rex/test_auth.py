"""
test_auth.py – Tests for /api/auth routes (login, create_user, me).
All tests verify successful (2xx) responses.
"""

import json


# ═══════════════════════════════════════════════════════════════════════════════
#  POST /api/auth/login
# ═══════════════════════════════════════════════════════════════════════════════

def test_login_as_ceo(client, request):
    """CEO logs in successfully."""
    payload = {"email": "ceo@test.com", "password": "ceo_pass"}

    res = client.post("/api/auth/login", json=payload)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert data["message"] == "Login successful"
    assert "token" in data
    assert data["user"]["email"] == "ceo@test.com"
    assert data["user"]["role"] == "ceo"


def test_login_as_manager(client, request):
    """Manager logs in successfully."""
    payload = {"email": "manager@test.com", "password": "manager_pass"}

    res = client.post("/api/auth/login", json=payload)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert data["message"] == "Login successful"
    assert "token" in data
    assert data["user"]["email"] == "manager@test.com"
    assert data["user"]["role"] == "manager"


def test_login_as_employee(client, request):
    """Employee logs in successfully."""
    payload = {"email": "employee@test.com", "password": "employee_pass"}

    res = client.post("/api/auth/login", json=payload)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert data["message"] == "Login successful"
    assert "token" in data
    assert data["user"]["email"] == "employee@test.com"
    assert data["user"]["role"] == "employee"


def test_login_as_client(client, request):
    """Client logs in successfully."""
    payload = {"email": "client@test.com", "password": "client_pass"}

    res = client.post("/api/auth/login", json=payload)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert data["message"] == "Login successful"
    assert "token" in data
    assert data["user"]["email"] == "client@test.com"
    assert data["user"]["role"] == "client"


# ═══════════════════════════════════════════════════════════════════════════════
#  POST /api/auth/create_user
# ═══════════════════════════════════════════════════════════════════════════════

def test_ceo_creates_manager(client, request, auth_ceo):
    """CEO creates a Manager successfully."""
    payload = {
        "name": "New Manager",
        "email": "newmanager@test.com",
        "password": "pass123",
        "role": "manager"
    }

    res = client.post("/api/auth/create_user", json=payload, headers=auth_ceo)
    request.node.response = res
    assert res.status_code == 201

    data = res.get_json()
    assert data["message"] == "User created successfully"
    assert data["user"]["email"] == "newmanager@test.com"
    assert data["user"]["role"] == "manager"


def test_ceo_creates_employee(client, request, auth_ceo):
    """CEO creates an Employee successfully."""
    payload = {
        "name": "New Employee",
        "email": "newemp@test.com",
        "password": "pass123",
        "role": "employee"
    }

    res = client.post("/api/auth/create_user", json=payload, headers=auth_ceo)
    request.node.response = res
    assert res.status_code == 201

    data = res.get_json()
    assert data["message"] == "User created successfully"
    assert data["user"]["role"] == "employee"


def test_ceo_creates_client(client, request, auth_ceo):
    """CEO creates a Client successfully."""
    payload = {
        "name": "New Client",
        "email": "newclient@test.com",
        "password": "pass123",
        "role": "client"
    }

    res = client.post("/api/auth/create_user", json=payload, headers=auth_ceo)
    request.node.response = res
    assert res.status_code == 201

    data = res.get_json()
    assert data["message"] == "User created successfully"
    assert data["user"]["role"] == "client"


def test_ceo_creates_freelancer(client, request, auth_ceo):
    """CEO creates a Freelancer successfully."""
    payload = {
        "name": "New Freelancer",
        "email": "newfreelancer@test.com",
        "password": "pass123",
        "role": "freelancer"
    }

    res = client.post("/api/auth/create_user", json=payload, headers=auth_ceo)
    request.node.response = res
    assert res.status_code == 201

    data = res.get_json()
    assert data["message"] == "User created successfully"
    assert data["user"]["role"] == "freelancer"
    assert data["user"]["is_freelancer"] is True


def test_manager_creates_employee(client, request, auth_manager):
    """Manager creates an Employee successfully."""
    payload = {
        "name": "Mgr Employee",
        "email": "mgremp@test.com",
        "password": "pass123",
        "role": "employee"
    }

    res = client.post("/api/auth/create_user", json=payload, headers=auth_manager)
    request.node.response = res
    assert res.status_code == 201

    data = res.get_json()
    assert data["message"] == "User created successfully"
    assert data["user"]["role"] == "employee"


def test_manager_creates_client(client, request, auth_manager):
    """Manager creates a Client successfully."""
    payload = {
        "name": "Mgr Client",
        "email": "mgrclient@test.com",
        "password": "pass123",
        "role": "client"
    }

    res = client.post("/api/auth/create_user", json=payload, headers=auth_manager)
    request.node.response = res
    assert res.status_code == 201

    data = res.get_json()
    assert data["message"] == "User created successfully"
    assert data["user"]["role"] == "client"


def test_manager_creates_freelancer(client, request, auth_manager):
    """Manager creates a Freelancer successfully."""
    payload = {
        "name": "Mgr Freelancer",
        "email": "mgrfreelancer@test.com",
        "password": "pass123",
        "role": "freelancer"
    }

    res = client.post("/api/auth/create_user", json=payload, headers=auth_manager)
    request.node.response = res
    assert res.status_code == 201

    data = res.get_json()
    assert data["message"] == "User created successfully"
    assert data["user"]["role"] == "freelancer"
    assert data["user"]["is_freelancer"] is True


def test_create_user_with_optional_fields(client, request, auth_ceo):
    """CEO creates a user with optional phone and skills fields."""
    payload = {
        "name": "Full User",
        "email": "fulluser@test.com",
        "password": "pass123",
        "role": "employee",
        "phone": "9876543210",
        "skills": "Python, Flask"
    }

    res = client.post("/api/auth/create_user", json=payload, headers=auth_ceo)
    request.node.response = res
    assert res.status_code == 201

    data = res.get_json()
    assert data["message"] == "User created successfully"
    assert data["user"]["name"] == "Full User"


# ═══════════════════════════════════════════════════════════════════════════════
#  GET /api/auth/me
# ═══════════════════════════════════════════════════════════════════════════════

def test_me_as_ceo(client, request, auth_ceo):
    """GET /me returns CEO user info."""
    res = client.get("/api/auth/me", headers=auth_ceo)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert data["email"] == "ceo@test.com"
    assert data["role"] == "ceo"
    assert data["name"] == "Alice CEO"
    assert "created_at" in data


def test_me_as_manager(client, request, auth_manager):
    """GET /me returns Manager user info."""
    res = client.get("/api/auth/me", headers=auth_manager)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert data["email"] == "manager@test.com"
    assert data["role"] == "manager"
    assert data["name"] == "Bob Manager"


def test_me_as_employee(client, request, auth_employee):
    """GET /me returns Employee user info."""
    res = client.get("/api/auth/me", headers=auth_employee)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert data["email"] == "employee@test.com"
    assert data["role"] == "employee"
    assert data["name"] == "Charlie Employee"


def test_me_as_client(client, request, auth_client):
    """GET /me returns Client user info."""
    res = client.get("/api/auth/me", headers=auth_client)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert data["email"] == "client@test.com"
    assert data["role"] == "client"
    assert data["name"] == "Diana Client"
    assert data["is_freelancer"] is False
