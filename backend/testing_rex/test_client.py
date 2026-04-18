"""
test_client.py – Tests for /api/clients routes (client portal endpoints).
All tests verify successful (2xx) responses.
"""

import json


# ═══════════════════════════════════════════════════════════════════════════════
#  GET /api/clients/my-projects
# ═══════════════════════════════════════════════════════════════════════════════

def test_get_my_projects_success(client, request, auth_client):
    """Client sees their own projects."""
    res = client.get("/api/clients/my-projects", headers=auth_client)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]["title"] == "Base Project"


def test_get_my_projects_filter_by_status(client, request, auth_client):
    """Client filters projects by status."""
    res = client.get("/api/clients/my-projects?status=InProgress", headers=auth_client)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert len(data) == 1
    assert data[0]["status"] == "InProgress"


def test_get_my_projects_filter_by_priority(client, request, auth_client):
    """Client filters projects by priority."""
    res = client.get("/api/clients/my-projects?priority=Medium", headers=auth_client)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert len(data) == 1
    assert data[0]["priority"] == "Medium"


# ═══════════════════════════════════════════════════════════════════════════════
#  POST /api/clients/request-project
# ═══════════════════════════════════════════════════════════════════════════════

def test_request_project_with_description(client, request, auth_client):
    """Client submits project request with description."""
    res = client.post(
        "/api/clients/request-project",
        data={"title": "My New Project", "description": "Build a website", "priority": "High"},
        headers={"Authorization": auth_client["Authorization"]},
        content_type="multipart/form-data"
    )
    request.node.response = res
    assert res.status_code == 201

    data = res.get_json()
    assert data["message"] == "Project request submitted successfully!"
    assert data["project"]["title"] == "My New Project"
    assert data["project"]["priority"] == "High"
    assert data["project"]["status"] == "Todo"
    assert data["sources_used"]["description"]


def test_request_project_with_budget_and_deadline(client, request, auth_client):
    """Client submits project with budget and deadline."""
    res = client.post(
        "/api/clients/request-project",
        data={
            "title": "Budget Project",
            "description": "Need this done quickly",
            "priority": "Medium",
            "budget": "5000",
            "deadline": "2026-12-31"
        },
        headers={"Authorization": auth_client["Authorization"]},
        content_type="multipart/form-data"
    )
    request.node.response = res
    assert res.status_code == 201

    data = res.get_json()
    assert data["project"]["budget"] == 5000.0
    assert data["project"]["deadline"] == "2026-12-31"


def test_request_project_low_priority(client, request, auth_client):
    """Client submits project with Low priority."""
    res = client.post(
        "/api/clients/request-project",
        data={"title": "Low Priority Project", "description": "Take your time"},
        headers={"Authorization": auth_client["Authorization"]},
        content_type="multipart/form-data"
    )
    request.node.response = res
    assert res.status_code == 201

    data = res.get_json()
    assert data["project"]["title"] == "Low Priority Project"
    assert data["project"]["manager"] is None  # pending approval


# ═══════════════════════════════════════════════════════════════════════════════
#  GET /api/clients/pending-requests
# ═══════════════════════════════════════════════════════════════════════════════

def test_get_pending_requests_success(client, request, auth_client):
    """Client sees their pending requests (no manager assigned)."""
    # Create a pending request first
    client.post(
        "/api/clients/request-project",
        data={"title": "Pending One", "description": "Waiting for approval"},
        headers={"Authorization": auth_client["Authorization"]},
        content_type="multipart/form-data"
    )

    res = client.get("/api/clients/pending-requests", headers=auth_client)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert isinstance(data, list)
    assert len(data) >= 1
    assert all(p["manager"] is None for p in data)


# ═══════════════════════════════════════════════════════════════════════════════
#  PUT /api/clients/request/<id>  (update pending request)
# ═══════════════════════════════════════════════════════════════════════════════

def test_update_pending_request_title(client, request, auth_client):
    """Client updates the title of their pending request."""
    # Create a pending request first
    create_res = client.post(
        "/api/clients/request-project",
        data={"title": "To Update", "description": "Original"},
        headers={"Authorization": auth_client["Authorization"]},
        content_type="multipart/form-data"
    )
    project_id = create_res.get_json()["project"]["project_id"]

    res = client.put(
        f"/api/clients/request/{project_id}",
        json={"title": "Updated Title"},
        headers=auth_client
    )
    request.node.response = res
    assert res.status_code == 200
    assert res.get_json()["project"]["title"] == "Updated Title"


def test_update_pending_request_priority(client, request, auth_client):
    """Client updates the priority of their pending request."""
    create_res = client.post(
        "/api/clients/request-project",
        data={"title": "Priority Change", "description": "Change priority"},
        headers={"Authorization": auth_client["Authorization"]},
        content_type="multipart/form-data"
    )
    project_id = create_res.get_json()["project"]["project_id"]

    res = client.put(
        f"/api/clients/request/{project_id}",
        json={"priority": "High"},
        headers=auth_client
    )
    request.node.response = res
    assert res.status_code == 200
    assert res.get_json()["project"]["priority"] == "High"


def test_update_pending_request_description(client, request, auth_client):
    """Client updates the description of their pending request."""
    create_res = client.post(
        "/api/clients/request-project",
        data={"title": "Desc Update", "description": "Old description"},
        headers={"Authorization": auth_client["Authorization"]},
        content_type="multipart/form-data"
    )
    project_id = create_res.get_json()["project"]["project_id"]

    res = client.put(
        f"/api/clients/request/{project_id}",
        json={"description": "New improved description"},
        headers=auth_client
    )
    request.node.response = res
    assert res.status_code == 200
    assert res.get_json()["message"] == "Request updated successfully"


# ═══════════════════════════════════════════════════════════════════════════════
#  DELETE /api/clients/request/<id>  (cancel pending request)
# ═══════════════════════════════════════════════════════════════════════════════

def test_cancel_pending_request_success(client, request, auth_client):
    """Client cancels their own pending request."""
    create_res = client.post(
        "/api/clients/request-project",
        data={"title": "To Cancel", "description": "Gonna cancel"},
        headers={"Authorization": auth_client["Authorization"]},
        content_type="multipart/form-data"
    )
    project_id = create_res.get_json()["project"]["project_id"]

    res = client.delete(f"/api/clients/request/{project_id}", headers=auth_client)
    request.node.response = res
    assert res.status_code == 200
    assert "cancelled" in res.get_json()["message"].lower()


# ═══════════════════════════════════════════════════════════════════════════════
#  GET /api/clients/project/<id>  (project details)
# ═══════════════════════════════════════════════════════════════════════════════

def test_get_project_details_success(client, request, auth_client, seed_ids):
    """Client gets details of their own project."""
    res = client.get(
        f"/api/clients/project/{seed_ids['project_id']}",
        headers=auth_client
    )
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert data["project_id"] == seed_ids["project_id"]
    assert data["title"] == "Base Project"
    assert data["status"] == "InProgress"
    assert "manager" in data
    assert "progress" in data
    assert "task_count" in data


# ═══════════════════════════════════════════════════════════════════════════════
#  GET /api/clients/project/<id>/tasks
# ═══════════════════════════════════════════════════════════════════════════════

def test_get_project_tasks_success(client, request, auth_client, seed_ids):
    """Client sees tasks from their own project."""
    res = client.get(
        f"/api/clients/project/{seed_ids['project_id']}/tasks",
        headers=auth_client
    )
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]["title"] == "Base Task"
    assert data[0]["status"] == "Todo"
    assert "assignee" in data[0]


# ═══════════════════════════════════════════════════════════════════════════════
#  GET /api/clients/project/<id>/comments
# ═══════════════════════════════════════════════════════════════════════════════

def test_get_project_comments_success(client, request, auth_client, seed_ids):
    """Client sees public comments on their project."""
    res = client.get(
        f"/api/clients/project/{seed_ids['project_id']}/comments",
        headers=auth_client
    )
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert isinstance(data, list)
    assert len(data) == 1  # only the public comment, not the internal one
    assert data[0]["message"] == "Initial public comment"
    assert "sender" in data[0]


# ═══════════════════════════════════════════════════════════════════════════════
#  POST /api/clients/project/<id>/comment
# ═══════════════════════════════════════════════════════════════════════════════

def test_add_comment_success(client, request, auth_client, seed_ids):
    """Client adds a comment to their own project."""
    res = client.post(
        f"/api/clients/project/{seed_ids['project_id']}/comment",
        json={"message": "Hello from client!"},
        headers=auth_client
    )
    request.node.response = res
    assert res.status_code == 201

    data = res.get_json()
    assert data["message"] == "Comment added successfully"
    assert data["comment"]["message"] == "Hello from client!"
    assert data["comment"]["sender"]["role"] == "Client"


def test_add_comment_with_task_id(client, request, auth_client, seed_ids):
    """Client adds a comment linked to a specific task."""
    res = client.post(
        f"/api/clients/project/{seed_ids['project_id']}/comment",
        json={"message": "Question about this task", "task_id": seed_ids["task_id"]},
        headers=auth_client
    )
    request.node.response = res
    assert res.status_code == 201

    data = res.get_json()
    assert data["comment"]["message"] == "Question about this task"


# ═══════════════════════════════════════════════════════════════════════════════
#  GET /api/clients/dashboard-stats
# ═══════════════════════════════════════════════════════════════════════════════

def test_dashboard_stats_success(client, request, auth_client):
    """Client gets their dashboard stats."""
    res = client.get("/api/clients/dashboard-stats", headers=auth_client)
    request.node.response = res
    assert res.status_code == 200

    data = res.get_json()
    assert "total_projects" in data
    assert "pending_requests" in data
    assert "ongoing_projects" in data
    assert "completed_projects" in data
    assert "total_budget_spent" in data
    assert data["total_projects"] >= 1
    assert data["ongoing_projects"] >= 1
