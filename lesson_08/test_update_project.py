import uuid

import pytest


def test_update_project_positive(projects_api, created_project):
    new_title = f"renamed {uuid.uuid4().hex[:8]}"

    response = projects_api.update(created_project, {"title": new_title})
    assert response.status_code == 200, response.text

    get = projects_api.get(created_project)
    assert get.status_code == 200, get.text
    assert get.json()["title"] == new_title, (
        f"Ожидалось '{new_title}', получено '{get.json().get('title')}'"
    )


def test_update_nonexistent_project_negative(projects_api):
    fake_id = str(uuid.uuid4())

    response = projects_api.update(fake_id, {"title": f"should fail {uuid.uuid4().hex[:6]}"})

    assert response.status_code == 404, response.text

    body = response.json()
    assert "message" in body, f"В теле ошибки нет message: {response.text}"
    assert isinstance(body["message"], str) and body["message"].strip(), (
        f"message пустой или не строка: {response.text}"
    )
