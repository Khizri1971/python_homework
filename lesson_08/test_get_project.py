import uuid

import pytest


def test_get_project_positive(projects_api, created_project, project_payload):
    response = projects_api.get(created_project)

    assert response.status_code == 200, response.text

    body = response.json()
    assert body["id"] == created_project, (
        f"GET вернул другой проект: ожидался {created_project}, получен {body.get('id')}"
    )
    assert body["title"] == project_payload["title"], (
        f"title не совпал: ожидалось '{project_payload['title']}', "
        f"получено '{body.get('title')}'"
    )


def test_get_nonexistent_project_negative(projects_api):
    fake_id = str(uuid.uuid4())

    response = projects_api.get(fake_id)

    assert response.status_code == 404, response.text

    body = response.json()
    assert "message" in body, f"В теле ошибки нет message: {response.text}"
    assert isinstance(body["message"], str) and body["message"].strip(), (
        f"message пустой или не строка: {response.text}"
    )
