import json

def test_create_task_success(client, request, auth_manager, seed_ids):
    payload = {
        "title": "Task 1",
        "project_id": seed_ids["project_id"],
        "assigned_to": seed_ids["employee_id"]
    }

    res = client.post("/api/tasks/", json=payload, headers=auth_manager)
    request.node.response = res 
    assert res.status_code == 201

    data = res.get_json()
    assert data["title"] == "Task 1"
    assert data["status"] == "Todo"
    assert data["project_id"] == seed_ids["project_id"]


def test_create_task_missing_title(client, request, auth_manager, seed_ids):
    payload = {"project_id": seed_ids["project_id"]}

    res = client.post("/api/tasks/", json=payload, headers=auth_manager)
    request.node.response = res 
    assert res.status_code == 400
    assert "title" in res.get_json()["error"]


def test_employee_cannot_create_task(client, request, auth_employee, seed_ids):
    payload = {"title": "X", "project_id": seed_ids["project_id"]}

    res = client.post("/api/tasks/", json=payload, headers=auth_employee)
    request.node.response = res 
    assert res.status_code == 403


def test_employee_update_only_own_task(client, request, auth_employee, seed_ids):
    payload = {"status": "Done"}

    res = client.put(f"/api/tasks/{seed_ids['task_id']}",
                     json=payload,
                     headers=auth_employee)
    request.node.response = res 
    assert res.status_code == 200
    assert res.get_json()["status"] == "Done"


def test_invalid_status_patch(client, request, auth_manager, seed_ids):
    res = client.patch(f"/api/tasks/{seed_ids['task_id']}/status",
                       json={"status": "INVALID"},
                       headers=auth_manager)
    request.node.response = res 
    assert res.status_code == 400


def test_valid_status_patch(client, request, auth_manager, seed_ids):
    res = client.patch(f"/api/tasks/{seed_ids['task_id']}/status",
                       json={"status": "Done"},
                       headers=auth_manager)
    request.node.response = res 
    assert res.status_code == 200
    assert res.get_json()["status"] == "Done"