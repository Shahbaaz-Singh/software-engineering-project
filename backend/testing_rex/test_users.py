"""
test_users.py – Tests for /api/users routes (list, get, update, delete users).
All tests verify successful (2xx) responses.
"""

import json


# ═══════════════════════════════════════════════════════════════════════════════
#  GET /api/users/  (list all users)
# ═══════════════════════════════════════════════════════════════════════════════

def test_get_users_as_ceo(client, request, auth_ceo):
    """CEO sees all users."""
    res = client.get("/api/users/", headers=auth_ceo)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert isinstance(data, list)
    assert len(data) == 4


def test_get_users_as_manager(client, request, auth_manager):
    """Manager sees all users."""
    res = client.get("/api/users/", headers=auth_manager)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert isinstance(data, list)
    assert len(data) == 4


def test_get_users_filter_by_role_employee(client, request, auth_ceo):
    """CEO filters users by Employee role."""
    res = client.get("/api/users/?role=Employee", headers=auth_ceo)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert len(data) == 1
    assert data[0]["role"] == "Employee"
    assert data[0]["name"] == "Charlie Employee"


def test_get_users_filter_by_role_manager(client, request, auth_ceo):
    """CEO filters users by Manager role."""
    res = client.get("/api/users/?role=Manager", headers=auth_ceo)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert len(data) == 1
    assert data[0]["role"] == "Manager"


def test_get_users_filter_by_role_client(client, request, auth_ceo):
    """CEO filters users by Client role."""
    res = client.get("/api/users/?role=Client", headers=auth_ceo)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert len(data) == 1
    assert data[0]["role"] == "Client"


# ═══════════════════════════════════════════════════════════════════════════════
#  GET /api/users/team
# ═══════════════════════════════════════════════════════════════════════════════

def test_get_team_as_ceo(client, request, auth_ceo):
    """CEO sees team members (CEO, Manager, Employee — non-freelancer)."""
    res = client.get("/api/users/team", headers=auth_ceo)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert isinstance(data, list)
    assert len(data) == 3
    roles = [u["role"] for u in data]
    assert "Client" not in roles


def test_get_team_as_manager(client, request, auth_manager):
    """Manager sees team members."""
    res = client.get("/api/users/team", headers=auth_manager)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert isinstance(data, list)
    assert len(data) == 3


# ═══════════════════════════════════════════════════════════════════════════════
#  GET /api/users/freelancers
# ═══════════════════════════════════════════════════════════════════════════════

def test_get_freelancers_as_ceo(client, request, auth_ceo):
    """CEO sees freelancers list (empty since none seeded)."""
    res = client.get("/api/users/freelancers", headers=auth_ceo)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert isinstance(data, list)
    assert len(data) == 0


def test_get_freelancers_as_manager(client, request, auth_manager):
    """Manager sees freelancers list."""
    res = client.get("/api/users/freelancers", headers=auth_manager)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert isinstance(data, list)


# ═══════════════════════════════════════════════════════════════════════════════
#  GET /api/users/clients
# ═══════════════════════════════════════════════════════════════════════════════

def test_get_clients_as_ceo(client, request, auth_ceo):
    """CEO sees client users."""
    res = client.get("/api/users/clients", headers=auth_ceo)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]["role"] == "Client"
    assert data[0]["name"] == "Diana Client"


def test_get_clients_as_manager(client, request, auth_manager):
    """Manager sees client users."""
    res = client.get("/api/users/clients", headers=auth_manager)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert len(data) == 1


# ═══════════════════════════════════════════════════════════════════════════════
#  GET /api/users/<id>  (single user)
# ═══════════════════════════════════════════════════════════════════════════════

def test_get_user_self_employee(client, request, auth_employee, seed_ids):
    """Employee views their own profile."""
    res = client.get(f"/api/users/{seed_ids['employee_id']}", headers=auth_employee)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert data["user_id"] == seed_ids["employee_id"]
    assert data["name"] == "Charlie Employee"
    assert data["role"] == "Employee"


def test_get_user_self_client(client, request, auth_client, seed_ids):
    """Client views their own profile."""
    res = client.get(f"/api/users/{seed_ids['client_id']}", headers=auth_client)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert data["user_id"] == seed_ids["client_id"]
    assert data["name"] == "Diana Client"


def test_get_user_ceo_views_employee(client, request, auth_ceo, seed_ids):
    """CEO can view any user's profile."""
    res = client.get(f"/api/users/{seed_ids['employee_id']}", headers=auth_ceo)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert data["user_id"] == seed_ids["employee_id"]
    assert data["name"] == "Charlie Employee"


def test_get_user_manager_views_client(client, request, auth_manager, seed_ids):
    """Manager can view any user's profile."""
    res = client.get(f"/api/users/{seed_ids['client_id']}", headers=auth_manager)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert data["user_id"] == seed_ids["client_id"]


# ═══════════════════════════════════════════════════════════════════════════════
#  PUT /api/users/<id>  (update user)
# ═══════════════════════════════════════════════════════════════════════════════

def test_update_user_self_name(client, request, auth_employee, seed_ids):
    """Employee updates their own name."""
    res = client.put(
        f"/api/users/{seed_ids['employee_id']}",
        json={"name": "Charlie Updated"},
        headers=auth_employee
    )
    request.node.response = res
    assert res.status_code == 200
    assert res.get_json()["name"] == "Charlie Updated"


def test_update_user_self_phone(client, request, auth_employee, seed_ids):
    """Employee updates their own phone."""
    res = client.put(
        f"/api/users/{seed_ids['employee_id']}",
        json={"phone": "9876543210"},
        headers=auth_employee
    )
    request.node.response = res
    assert res.status_code == 200
    assert res.get_json()["phone"] == "9876543210"


def test_update_user_self_bio(client, request, auth_employee, seed_ids):
    """Employee updates their own bio."""
    res = client.put(
        f"/api/users/{seed_ids['employee_id']}",
        json={"bio": "I love coding"},
        headers=auth_employee
    )
    request.node.response = res
    assert res.status_code == 200
    assert res.get_json()["bio"] == "I love coding"


def test_update_user_self_skills(client, request, auth_employee, seed_ids):
    """Employee updates their skills."""
    res = client.put(
        f"/api/users/{seed_ids['employee_id']}",
        json={"skills": "Python, Flask, React"},
        headers=auth_employee
    )
    request.node.response = res
    assert res.status_code == 200
    assert res.get_json()["skills"] == "Python, Flask, React"


def test_update_user_self_social_links(client, request, auth_employee, seed_ids):
    """Employee updates their social links."""
    payload = {
        "github": "https://github.com/charlie",
        "linkedin": "https://linkedin.com/in/charlie",
        "twitter": "https://twitter.com/charlie",
        "website": "https://charlie.dev"
    }

    res = client.put(
        f"/api/users/{seed_ids['employee_id']}",
        json=payload,
        headers=auth_employee
    )
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert data["github"] == "https://github.com/charlie"
    assert data["linkedin"] == "https://linkedin.com/in/charlie"
    assert data["twitter"] == "https://twitter.com/charlie"
    assert data["website"] == "https://charlie.dev"


def test_update_user_ceo_updates_employee(client, request, auth_ceo, seed_ids):
    """CEO can update any user's profile."""
    res = client.put(
        f"/api/users/{seed_ids['employee_id']}",
        json={"name": "Employee Renamed"},
        headers=auth_ceo
    )
    request.node.response = res
    assert res.status_code == 200
    assert res.get_json()["name"] == "Employee Renamed"


def test_update_user_ceo_changes_role(client, request, auth_ceo, seed_ids):
    """CEO changes a user's role."""
    res = client.put(
        f"/api/users/{seed_ids['employee_id']}",
        json={"role": "Manager"},
        headers=auth_ceo
    )
    request.node.response = res
    assert res.status_code == 200
    assert res.get_json()["role"] == "Manager"


def test_update_client_company_info(client, request, auth_client, seed_ids):
    """Client updates their company and industry info."""
    res = client.put(
        f"/api/users/{seed_ids['client_id']}",
        json={"company": "Acme Corp", "industry": "Tech", "location": "New York"},
        headers=auth_client
    )
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert data["company"] == "Acme Corp"
    assert data["industry"] == "Tech"
    assert data["location"] == "New York"


# ═══════════════════════════════════════════════════════════════════════════════
#  DELETE /api/users/<id>
# ═══════════════════════════════════════════════════════════════════════════════

def test_delete_user_as_ceo(client, request, auth_ceo, seed_ids):
    """CEO deletes an employee."""
    res = client.delete(f"/api/users/{seed_ids['employee_id']}", headers=auth_ceo)
    request.node.response = res
    assert res.status_code == 200
    assert res.get_json()["message"] == "User deleted"


def test_delete_client_user_as_ceo(client, request, auth_ceo, seed_ids):
    """CEO deletes a client user."""
    res = client.delete(f"/api/users/{seed_ids['client_id']}", headers=auth_ceo)
    request.node.response = res
    assert res.status_code == 200
    assert res.get_json()["message"] == "User deleted"
