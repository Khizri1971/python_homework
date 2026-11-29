import uuid

import pytest


def test_create_project_positive(projects_api, project_payload, cleanup):
    response = projects_api.create(project_payload)

    assert response.status_code == 201, response.text

    body = response.json()
    assert "id" in body, f"В ответе нет id: {body}"
    cleanup.append(body["id"])

    try:
        uuid.UUID(body["id"])
    except ValueError:
        pytest.fail(f"id не является UUID: {body['id']}")


def test_create_project_without_title_negative(projects_api):
    response = projects_api.create({})

    assert response.status_code == 400, response.text

    body = response.json()
    assert "message" in body, f"В теле ошибки нет message: {response.text}"
    assert isinstance(body["message"], str) and body["message"].strip(), (
        f"message пустой или не строка: {response.text}"
    )
