"""Tests for the in-memory todo API."""

import pytest
from fastapi.testclient import TestClient

from app import app, reset_todos


@pytest.fixture(autouse=True)
def reset_data():
    """Ensure every test starts (and ends) with an empty todo list."""

    reset_todos()
    yield
    reset_todos()


@pytest.fixture
def client():
    """Provide a TestClient for the FastAPI application."""

    with TestClient(app) as test_client:
        yield test_client


def test_create_todo_uses_false_as_the_default_completed_value(client):
    response = client.post(
        "/todos",
        json={"title": "Write tests", "description": "Cover all todo endpoints"},
    )

    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "title": "Write tests",
        "description": "Cover all todo endpoints",
        "completed": False,
    }


def test_create_todo_accepts_completed_value(client):
    response = client.post(
        "/todos",
        json={
            "title": "Already finished",
            "description": "Created as completed",
            "completed": True,
        },
    )

    assert response.status_code == 200
    assert response.json()["completed"] is True


def test_list_todos_returns_all_created_todos(client):
    client.post("/todos", json={"title": "First", "description": "One"})
    client.post("/todos", json={"title": "Second", "description": "Two"})

    response = client.get("/todos")

    assert response.status_code == 200
    assert [todo["title"] for todo in response.json()] == ["First", "Second"]


def test_get_todo_returns_requested_todo(client):
    created = client.post(
        "/todos", json={"title": "Find me", "description": "A saved todo"}
    ).json()

    response = client.get(f"/todos/{created['id']}")

    assert response.status_code == 200
    assert response.json() == created


def test_get_todo_returns_404_for_missing_id(client):
    response = client.get("/todos/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Todo not found"}


def test_update_todo_changes_the_requested_fields(client):
    created = client.post(
        "/todos", json={"title": "Old title", "description": "Old description"}
    ).json()

    response = client.put(
        f"/todos/{created['id']}",
        json={"title": "New title", "description": "New description", "completed": True},
    )

    assert response.status_code == 200
    assert response.json() == {
        "id": created["id"],
        "title": "New title",
        "description": "New description",
        "completed": True,
    }


def test_update_todo_returns_404_for_missing_id(client):
    response = client.put(
        "/todos/999", json={"title": "Missing", "description": "Does not exist"}
    )

    assert response.status_code == 404
    assert response.json() == {"detail": "Todo not found"}


def test_delete_todo_removes_it_from_the_list(client):
    created = client.post(
        "/todos", json={"title": "Delete me", "description": "Temporary todo"}
    ).json()

    response = client.delete(f"/todos/{created['id']}")

    assert response.status_code == 200
    assert response.json() == created
    assert client.get(f"/todos/{created['id']}").status_code == 404
    assert client.get("/todos").json() == []


def test_delete_todo_returns_404_for_missing_id(client):
    response = client.delete("/todos/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Todo not found"}


def test_fixture_resets_todo_data_between_tests(client):
    client.post("/todos", json={"title": "Temporary", "description": "Only in this test"})

    assert len(client.get("/todos").json()) == 1
