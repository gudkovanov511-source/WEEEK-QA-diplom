import os
import pytest
from faker import Faker
from api.base_api import BaseApi
from api.project_api import ProjectApi
from test_data.data_provider import DataProvider

fake = Faker("ru_RU")


@pytest.mark.api
def test_create_project(api_client: BaseApi) -> None:
    """Создание проекта через API."""
    project_api = ProjectApi(api_client)
    base_name = DataProvider().get_project_name()
    name = f"{base_name} {fake.unique.word()}"

    response = project_api.create_project(name)
    assert response.status_code in (200, 201)
    data = response.json()
    project_id = data["project"]["id"]

    try:
        assert data["success"] is True
        assert data["project"]["name"] == name
    finally:
        project_api.delete_project(project_id)


@pytest.mark.api
def test_delete_project(
    api_client: BaseApi, api_project: dict
) -> None:
    """Удаление проекта через API."""
    project_api = ProjectApi(api_client)
    response = project_api.delete_project(api_project["id"])
    assert response.status_code == 200
    assert response.json()["success"] is True


@pytest.mark.api
def test_create_project_invalid_token() -> None:
    """Невалидный токен — ожидаем 401."""
    base_url = os.getenv("WEEEK_API_BASE_URL")
    invalid_client = BaseApi(
        base_url=base_url, token="invalid_token"
    )
    project_api = ProjectApi(invalid_client)
    response = project_api.create_project("Проект с невалидным токеном")
    assert response.status_code == 401


@pytest.mark.api
def test_delete_nonexistent_project(api_client: BaseApi) -> None:
    """Удаление несуществующего проекта — ожидаем 404."""
    project_api = ProjectApi(api_client)
    response = project_api.delete_project(999999999)
    assert response.status_code == 404
