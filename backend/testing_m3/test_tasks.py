"""
test_tasks.py  -  1 test case per API endpoint (with detailed output)
"""

import json


# ── Helper for pretty output ────────────────────────────────────────────────

def print_test_case(name, url, method, payload, expected_status, response):
    print("\n==============================")
    print(f"TEST: {name}")
    print(f"Page being tested: {url}")

    print("Inputs:")
    print(f"  Request Method: {method}")
    if payload:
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


# -- POST /api/tasks/ ----------------------------------------------------------

def test_create_task(client, auth_manager, seed_ids):
    url = "http://127.0.0.1:5000/api/tasks/"

    payload = {
        "project_id": seed_ids["project_id"],
        "title": "Design Mockups",
        "status": "Todo",
    }

    response = client.post("/api/tasks/", json=payload, headers=auth_manager)

    print_test_case("Create Task", url, "POST", payload, 201, response)

    assert response.status_code == 201
    data = response.get_json()
    assert data["title"] == "Design Mockups"
    assert data["status"] == "Todo"
    assert "task_id" in data


# -- GET /api/tasks/<task_id> --------------------------------------------------

def test_get_task(client, auth_employee, seed_ids):
    url = f"http://127.0.0.1:5000/api/tasks/{seed_ids['task_id']}"

    response = client.get(f"/api/tasks/{seed_ids['task_id']}", headers=auth_employee)

    print_test_case("Get Task", url, "GET", None, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    assert data["task_id"] == seed_ids["task_id"]
    assert data["title"] == "Base Task"


# -- PUT /api/tasks/<task_id> --------------------------------------------------

def test_update_task(client, auth_manager, seed_ids):
    url = f"http://127.0.0.1:5000/api/tasks/{seed_ids['task_id']}"

    payload = {"title": "Updated Title", "status": "InProgress"}

    response = client.put(
        f"/api/tasks/{seed_ids['task_id']}",
        json=payload,
        headers=auth_manager,
    )

    print_test_case("Update Task", url, "PUT", payload, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    assert data["title"] == "Updated Title"
    assert data["status"] == "InProgress"


# -- DELETE /api/tasks/<task_id> -----------------------------------------------

def test_delete_task(client, auth_manager, seed_ids):
    url = "http://127.0.0.1:5000/api/tasks/<task_id>"

    new = client.post(
        "/api/tasks/",
        json={"project_id": seed_ids["project_id"], "title": "To Delete"},
        headers=auth_manager,
    )
    task_id = new.get_json()["task_id"]

    response = client.delete(f"/api/tasks/{task_id}", headers=auth_manager)

    print_test_case(
        "Delete Task",
        f"http://127.0.0.1:5000/api/tasks/{task_id}",
        "DELETE",
        None,
        200,
        response
    )

    assert response.status_code == 200
    assert response.get_json()["message"] == "Task deleted"


# -- PATCH /api/tasks/<task_id>/status -----------------------------------------

def test_update_task_status(client, auth_manager, seed_ids):
    url = f"http://127.0.0.1:5000/api/tasks/{seed_ids['task_id']}/status"

    payload = {"status": "InProgress"}

    response = client.patch(
        f"/api/tasks/{seed_ids['task_id']}/status",
        json=payload,
        headers=auth_manager,
    )

    print_test_case("Update Task Status", url, "PATCH", payload, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    assert data["message"] == "Status updated"
    assert data["status"] == "InProgress"