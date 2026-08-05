import pytest
from datetime import datetime


def test_create_task_valid_returns_201_with_full_body(client):
    payload = {
        "title": "Full task",
        "description": "desc",
        "status": "ToDo",
        "priority": "High",
        "assignee": "alice",
    }
    r = client.post("/tasks", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert data["title"] == "Full task"
    assert data["description"] == "desc"
    assert data["status"] == "ToDo"
    assert data["priority"] == "High"
    assert data["assignee"] == "alice"
    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data


def test_create_task_missing_title_returns_422(client):
    payload = {"description": "no title"}
    r = client.post("/tasks", json=payload)
    assert r.status_code == 422


def test_create_task_blank_title_returns_422(client):
    payload = {"title": "   "}
    r = client.post("/tasks", json=payload)
    assert r.status_code == 422


def test_create_task_invalid_priority_returns_422(client):
    payload = {"title": "x", "priority": "NotARealPriority"}
    r = client.post("/tasks", json=payload)
    assert r.status_code == 422


def test_create_task_unknown_field_returns_422(client):
    payload = {"title": "x", "unknown": "field"}
    r = client.post("/tasks", json=payload)
    assert r.status_code == 422


def test_list_tasks_empty_returns_200_and_empty_list(client):
    r = client.get("/tasks")
    assert r.status_code == 200
    assert r.json() == []


def test_list_tasks_filter_by_status_no_match_returns_200_and_empty_list(client, created_task):
    r = client.get("/tasks", params={"status": "Done"})
    assert r.status_code == 200
    assert r.json() == []


def test_list_tasks_filter_by_priority_returns_only_matches(client):
    # create two tasks with different priorities
    r1 = client.post("/tasks", json={"title": "a", "priority": "Low"})
    r2 = client.post("/tasks", json={"title": "b", "priority": "High"})
    assert r1.status_code == 201 and r2.status_code == 201
    r = client.get("/tasks", params={"priority": "High"})
    assert r.status_code == 200
    data = r.json()
    assert all(item["priority"] == "High" for item in data)
    assert any(item["id"] == r2.json()["id"] for item in data)


def test_get_task_by_id_returns_task(client, created_task):
    task_id = created_task["id"]
    r = client.get(f"/tasks/{task_id}")
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == task_id
    assert data["title"] == "fixture task"


def test_get_task_by_id_not_found_returns_404_with_detail(client):
    r = client.get("/tasks/nonexistent")
    assert r.status_code == 404
    data = r.json()
    assert "detail" in data


def test_patch_partial_update_keeps_other_fields(client):
    # create
    r = client.post("/tasks", json={"title": "orig", "priority": "Medium", "status": "ToDo"})
    assert r.status_code == 201
    original = r.json()
    task_id = original["id"]

    # patch title only
    pr = client.patch(f"/tasks/{task_id}", json={"title": "updated title"})
    assert pr.status_code == 200
    updated = pr.json()
    assert updated["title"] == "updated title"
    assert updated["priority"] == original["priority"]
    assert updated["status"] == original["status"]


def test_patch_title_with_only_whitespace_returns_422_validation_error(client):
    create_response = client.post("/tasks", json={"title": "original task"})
    assert create_response.status_code == 201
    task_id = create_response.json()["id"]

    patch_response = client.patch(f"/tasks/{task_id}", json={"title": "   "})
    assert patch_response.status_code == 422
    detail = patch_response.json()["detail"]
    assert any("title must not be blank" in item.get("msg", "") for item in detail)


def test_patch_unsupported_status_value_returns_422_validation_error(client):
    create_response = client.post("/tasks", json={"title": "original task", "status": "ToDo"})
    assert create_response.status_code == 201
    task_id = create_response.json()["id"]

    patch_response = client.patch(f"/tasks/{task_id}", json={"status": "Waiting"})
    assert patch_response.status_code == 422
    detail = patch_response.json()["detail"]
    assert any("Input should be" in item.get("msg", "") for item in detail)


def test_patch_unsupported_priority_value_returns_422_validation_error(client):
    create_response = client.post("/tasks", json={"title": "original task", "priority": "Medium"})
    assert create_response.status_code == 201
    task_id = create_response.json()["id"]

    patch_response = client.patch(f"/tasks/{task_id}", json={"priority": "Urgent"})
    assert patch_response.status_code == 422
    detail = patch_response.json()["detail"]
    assert any("Input should be" in item.get("msg", "") for item in detail)


def test_patch_done_to_InProgress_transition_returns_200(client):
    create_response = client.post("/tasks", json={"title": "original task", "status": "Done"})
    assert create_response.status_code == 201
    task_id = create_response.json()["id"]

    patch_response = client.patch(f"/tasks/{task_id}", json={"status": "InProgress"})
    assert patch_response.status_code == 200
    assert patch_response.json()["status"] == "InProgress"


def test_patch_unexpected_field_returns_422_validation_error(client):
    create_response = client.post("/tasks", json={"title": "original task"})
    assert create_response.status_code == 201
    task_id = create_response.json()["id"]

    patch_response = client.patch(f"/tasks/{task_id}", json={"note": "unexpected"})
    assert patch_response.status_code == 422
    detail = patch_response.json()["detail"]
    assert any("Extra inputs are not permitted" in item.get("msg", "") for item in detail)


def test_patch_empty_json_object_returns_task_unchanged(client):
    create_response = client.post(
        "/tasks",
        json={"title": "original task", "status": "ToDo", "priority": "Medium"},
    )
    assert create_response.status_code == 201
    task_id = create_response.json()["id"]

    patch_response = client.patch(f"/tasks/{task_id}", json={})
    assert patch_response.status_code == 200
    assert patch_response.json()["id"] == task_id
    assert patch_response.json()["title"] == "original task"


def test_patch_not_found_returns_404(client):
    r = client.patch("/tasks/missing-id", json={"title": "x"})
    assert r.status_code == 404


def test_patch_valid_transition_todo_to_InProgress_returns_200(client):
    r = client.post("/tasks", json={"title": "t1", "status": "ToDo"})
    assert r.status_code == 201
    task_id = r.json()["id"]

    pr = client.patch(f"/tasks/{task_id}", json={"status": "InProgress"})
    assert pr.status_code == 200
    assert pr.json()["status"] == "InProgress"


def test_patch_invalid_transition_todo_to_done_returns_422(client):
    r = client.post("/tasks", json={"title": "t2", "status": "ToDo"})
    assert r.status_code == 201
    task_id = r.json()["id"]

    pr = client.patch(f"/tasks/{task_id}", json={"status": "Done"})
    assert pr.status_code == 422


def test_patch_same_status_returns_422(client):
    r = client.post("/tasks", json={"title": "t3", "status": "ToDo"})
    assert r.status_code == 201
    task_id = r.json()["id"]

    pr = client.patch(f"/tasks/{task_id}", json={"status": "ToDo"})
    assert pr.status_code == 422


def test_delete_existing_returns_204_no_body(client):
    r = client.post("/tasks", json={"title": "delete"})
    assert r.status_code == 201
    task_id = r.json()["id"]

    dr = client.delete(f"/tasks/{task_id}")
    assert dr.status_code == 204
    assert dr.content == b""


def test_delete_missing_returns_404(client):
    dr = client.delete("/tasks/nope")
    assert dr.status_code == 404


def test_create_task_with_due_date_returns_201(client):
    due_date = "2026-08-01T12:00:00Z"
    payload = {
        "title": "due date task",
        "due_date": due_date,
    }
    r = client.post("/tasks", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert "due_date" in data
    assert datetime.fromisoformat(data["due_date"].replace("Z", "+00:00")) == datetime.fromisoformat(due_date.replace("Z", "+00:00"))


def test_patch_due_date_updates_successfully(client):
    create_response = client.post("/tasks", json={"title": "patch due date"})
    assert create_response.status_code == 201
    task_id = create_response.json()["id"]

    new_due_date = "2026-09-01T09:00:00Z"
    patch_response = client.patch(f"/tasks/{task_id}", json={"due_date": new_due_date})
    assert patch_response.status_code == 200
    updated = patch_response.json()
    assert updated["id"] == task_id
    assert "due_date" in updated
    assert datetime.fromisoformat(updated["due_date"].replace("Z", "+00:00")) == datetime.fromisoformat(new_due_date.replace("Z", "+00:00"))


def test_create_task_with_tags_returns_trimmed_tags(client):
    payload = {
        "title": "tagged task",
        "tags": [" urgent ", "  backlog"],
    }
    r = client.post("/tasks", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert data["tags"] == ["urgent", "backlog"]


def test_create_task_with_empty_tag_returns_422(client):
    payload = {"title": "bad tag", "tags": ["   "]}
    r = client.post("/tasks", json=payload)
    assert r.status_code == 422
