"""
test_comments.py  -  1 test case per API endpoint (with detailed output)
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


# -- POST /api/comments/ -------------------------------------------------------

def test_create_comment(client, auth_employee, seed_ids):
    url = "http://127.0.0.1:5000/api/comments/"
    payload = {"project_id": seed_ids["project_id"], "message": "Looks good to me"}

    response = client.post("/api/comments/", json=payload, headers=auth_employee)

    print_test_case(
        "Create Comment",
        url,
        "POST",
        payload,
        201,
        response
    )

    assert response.status_code == 201
    data = response.get_json()
    assert data["message"] == "Looks good to me"
    assert "comment_id" in data


# -- GET /api/comments/project/<project_id> ------------------------------------

def test_get_project_comments(client, auth_manager, seed_ids):
    url = f"http://127.0.0.1:5000/api/comments/project/{seed_ids['project_id']}"

    response = client.get(url.replace("http://127.0.0.1:5000", ""), headers=auth_manager)

    print_test_case(
        "Get Project Comments",
        url,
        "GET",
        None,
        200,
        response
    )

    assert response.status_code == 200
    assert isinstance(response.get_json(), list)


# -- GET /api/comments/task/<task_id> ------------------------------------------

def test_get_task_comments(client, auth_employee, seed_ids):
    url = f"http://127.0.0.1:5000/api/comments/task/{seed_ids['task_id']}"

    response = client.get(url.replace("http://127.0.0.1:5000", ""), headers=auth_employee)

    print_test_case(
        "Get Task Comments",
        url,
        "GET",
        None,
        200,
        response
    )

    assert response.status_code == 200
    assert isinstance(response.get_json(), list)


# -- DELETE /api/comments/<comment_id> -----------------------------------------

def test_delete_comment(client, auth_employee, seed_ids):
    url = "http://127.0.0.1:5000/api/comments/<comment_id>"

    # create comment first
    post = client.post(
        "/api/comments/",
        json={"project_id": seed_ids["project_id"], "message": "Delete me"},
        headers=auth_employee,
    )
    comment_id = post.get_json()["comment_id"]

    delete_url = f"/api/comments/{comment_id}"
    response = client.delete(delete_url, headers=auth_employee)

    print_test_case(
        "Delete Comment",
        f"http://127.0.0.1:5000/api/comments/{comment_id}",
        "DELETE",
        None,
        200,
        response
    )

    assert response.status_code == 200
    assert response.get_json()["message"] == "Comment deleted"