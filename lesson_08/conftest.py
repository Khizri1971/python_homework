import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("YOUGILE_TOKEN")
BASE_URL = os.getenv("YOUGILE_BASE_URL")

from api.yougile_api import YougileProjects


@pytest.fixture
def headers():
    return {
        "Authorization": f"Bearer {os.environ['YOUGILE_TOKEN']}",
        "Content-Type": "application/json",
    }


@pytest.fixture
def projects_api(headers):
    return YougileProjects(headers)


@pytest.fixture
def project_payload():
    return {"title": f"pytest project {uuid.uuid4().hex[:8]}"}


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
