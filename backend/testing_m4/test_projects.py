import json

def test_create_project_success(client, request, auth_manager, seed_ids):
    payload = {
        "title": "New Project",
        "description": "Test project",
        "client_id": seed_ids["client_id"]
    }

    res = client.post("/api/projects/", data=json.dumps(payload), headers=auth_manager)
    request.node.response = res 
    assert res.status_code == 201

    data = res.get_json()
    assert data["title"] == "New Project"
    assert data["status"] == "Todo"
    assert data["client"]["user_id"] == seed_ids["client_id"]


def test_create_project_missing_title(client, request, auth_manager):
    res = client.post("/api/projects/", json={}, headers=auth_manager)
    request.node.response = res 
    assert res.status_code == 400
    assert "title" in res.get_json()["error"]


def test_employee_cannot_create_project(client, request, auth_employee):
    res = client.post("/api/projects/", json={"title": "X"}, headers=auth_employee)
    request.node.response = res 
    assert res.status_code == 403


def test_get_projects_client_only_sees_own(client, request, auth_client):
    res = client.get("/api/projects/", headers=auth_client)
    request.node.response = res 
    assert res.status_code == 200

    data = res.get_json()
    assert isinstance(data, list)
    assert len(data) == 1  # seeded only one


def test_update_project(client, request, auth_manager, seed_ids):
    payload = {"title": "Updated"}
    res = client.put(f"/api/projects/{seed_ids['project_id']}",
                     json=payload,
                     headers=auth_manager)
    request.node.response = res 
    assert res.status_code == 200
    assert res.get_json()["title"] == "Updated"


def test_delete_project(client, request, auth_manager, seed_ids):
    res = client.delete(f"/api/projects/{seed_ids['project_id']}",
                        headers=auth_manager)
    request.node.response = res 
    assert res.status_code == 200
    assert res.get_json()["message"] == "Project deleted"