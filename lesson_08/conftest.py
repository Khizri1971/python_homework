import os
import uuid

import pytest
from dotenv import load_dotenv

from api.yougile_api import YougileProjects

load_dotenv()


@pytest.fixture
def base_url() -> str:
    return os.environ["YOUGILE_BASE_URL"]


@pytest.fixture
def headers(base_url) -> dict:
    token = os.getenv("YOUGILE_TOKEN")
    assert token, (
        "Не найден YOUGILE_TOKEN. Скопируйте .env.example в .env "
        "и подставьте свой ключ из YouGile → Настройки компании → API-ключи"
    )
    return {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }


@pytest.fixture
def projects_api(base_url, headers) -> YougileProjects:
    return YougileProjects(base_url, headers)


@pytest.fixture
def project_payload() -> dict:
    return {"title": f"Autotest project {uuid.uuid4().hex[:8]}"}


@pytest.fixture
def created_project(projects_api, project_payload):
    response = projects_api.create(project_payload)
    assert response.status_code == 201, response.text
    project_id = response.json()["id"]
    yield project_id
    projects_api.delete(project_id)


@pytest.fixture
def cleanup(projects_api):
    created_ids = []
    yield created_ids
    for project_id in created_ids:
        projects_api.delete(project_id)
