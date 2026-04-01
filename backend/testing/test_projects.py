"""
test_projects.py  -  1 test case per API endpoint (with detailed output)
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


# -- GET /api/projects/ --------------------------------------------------------

def test_get_projects(client, auth_ceo):
    url = "http://127.0.0.1:5000/api/projects/"

    response = client.get("/api/projects/", headers=auth_ceo)

    print_test_case("Get Projects", url, "GET", None, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) >= 1


# -- GET /api/projects/stats/overview ------------------------------------------

def test_get_project_stats(client, auth_ceo):
    url = "http://127.0.0.1:5000/api/projects/stats/overview"

    response = client.get("/api/projects/stats/overview", headers=auth_ceo)

    print_test_case("Get Project Stats", url, "GET", None, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    for key in ["total", "todo", "in_progress", "completed", "blocked"]:
        assert key in data
        assert isinstance(data[key], int)


# -- GET /api/projects/<project_id> --------------------------------------------

def test_get_project(client, auth_ceo, seed_ids):
    url = f"http://127.0.0.1:5000/api/projects/{seed_ids['project_id']}"

    response = client.get(f"/api/projects/{seed_ids['project_id']}", headers=auth_ceo)

    print_test_case("Get Project", url, "GET", None, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    assert data["project_id"] == seed_ids["project_id"]
    assert data["title"] == "Base Project"


# -- POST /api/projects/ -------------------------------------------------------

def test_create_project(client, auth_ceo, seed_ids):
    url = "http://127.0.0.1:5000/api/projects/"

    payload = {
        "title": "New CRM System",
        "priority": "High",
        "budget": 50000,
        "client_id": seed_ids["client_id"],
    }

    response = client.post("/api/projects/", json=payload, headers=auth_ceo)

    print_test_case("Create Project", url, "POST", payload, 201, response)

    assert response.status_code == 201
    data = response.get_json()
    assert data["title"] == "New CRM System"
    assert data["priority"] == "High"
    assert "project_id" in data


# -- PUT /api/projects/<project_id> --------------------------------------------

def test_update_project(client, auth_ceo, seed_ids):
    url = f"http://127.0.0.1:5000/api/projects/{seed_ids['project_id']}"

    payload = {"title": "Renamed Project", "status": "Completed"}

    response = client.put(
        f"/api/projects/{seed_ids['project_id']}",
        json=payload,
        headers=auth_ceo,
    )

    print_test_case("Update Project", url, "PUT", payload, 200, response)

    assert response.status_code == 200
    data = response.get_json()
    assert data["title"] == "Renamed Project"
    assert data["status"] == "Completed"
    assert data["completed_at"] is not None


# -- DELETE /api/projects/<project_id> -----------------------------------------

def test_delete_project(client, auth_ceo):
    url = "http://127.0.0.1:5000/api/projects/<project_id>"

    new = client.post(
        "/api/projects/",
        json={"title": "To Delete"},
        headers=auth_ceo,
    )
    project_id = new.get_json()["project_id"]

    response = client.delete(f"/api/projects/{project_id}", headers=auth_ceo)

    print_test_case(
        "Delete Project",
        f"http://127.0.0.1:5000/api/projects/{project_id}",
        "DELETE",
        None,
        200,
        response
    )

    assert response.status_code == 200
    assert response.get_json()["message"] == "Project deleted"


# -- GET /api/projects/<project_id>/tasks --------------------------------------

def test_get_project_tasks(client, auth_manager, seed_ids):
    url = f"http://127.0.0.1:5000/api/projects/{seed_ids['project_id']}/tasks"

    response = client.get(
        f"/api/projects/{seed_ids['project_id']}/tasks",
        headers=auth_manager,
    )

    print_test_case("Get Project Tasks", url, "GET", None, 200, response)

    assert response.status_code == 200
    tasks = response.get_json()
    assert isinstance(tasks, list)
    assert len(tasks) >= 1


# -- GET /api/projects/<project_id>/comments -----------------------------------

def test_get_project_comments(client, auth_ceo, seed_ids):
    url = f"http://127.0.0.1:5000/api/projects/{seed_ids['project_id']}/comments"

    response = client.get(
        f"/api/projects/{seed_ids['project_id']}/comments",
        headers=auth_ceo,
    )

    print_test_case("Get Project Comments", url, "GET", None, 200, response)

    assert response.status_code == 200
    assert isinstance(response.get_json(), list)