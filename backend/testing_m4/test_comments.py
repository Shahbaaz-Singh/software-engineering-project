import json

def test_create_comment_success(client, request, auth_manager, seed_ids):
    payload = {
        "message": "Hello",
        "project_id": seed_ids["project_id"]
    }

    res = client.post("/api/comments/", json=payload, headers=auth_manager)
    request.node.response = res 
    assert res.status_code == 201

    data = res.get_json()
    assert data["message"] == "Hello"
    assert data["project_id"] == seed_ids["project_id"]


def test_create_comment_missing_message(client, request, auth_manager, seed_ids):
    payload = {"project_id": seed_ids["project_id"]}

    res = client.post("/api/comments/", json=payload, headers=auth_manager)
    request.node.response = res 
    assert res.status_code == 400


def test_client_cannot_internal_comment(client, request, auth_client, seed_ids):
    payload = {
        "message": "Hi",
        "project_id": seed_ids["project_id"],
        "is_internal": True
    }

    res = client.post("/api/comments/", json=payload, headers=auth_client)
    request.node.response = res 
    assert res.status_code == 403


def test_get_project_comments(client, request, auth_manager, seed_ids):
    res = client.get(f"/api/comments/project/{seed_ids['project_id']}",
                     headers=auth_manager)
    request.node.response = res 
    assert res.status_code == 200
    assert isinstance(res.get_json(), list)


def test_delete_comment_permission(client, request, auth_manager, seed_ids):
    # create comment first
    res_create = client.post("/api/comments/",
                      json={"message": "X", "project_id": seed_ids["project_id"]},
                      headers=auth_manager)
    
    comment_id = res_create.get_json()["comment_id"]

    res_delete = client.delete(f"/api/comments/{comment_id}",
                        headers=auth_manager)
    request.node.response = res_delete 
    assert res_delete.status_code == 200