import pytest
from faker import Faker
from api.base_api import BaseApi
from api.task_api import TaskApi
from test_data.data_provider import DataProvider

fake = Faker("ru_RU")


@pytest.mark.api
def test_create_task(
    api_client: BaseApi, api_project: dict
) -> None:
    """Создание задачи в проекте через API."""
    task_api = TaskApi(api_client)
    base_title = DataProvider().get_task_title()
    title = f"{base_title} {fake.unique.word()}"

    response = task_api.create_task(title, api_project["id"])
    assert response.status_code in (200, 201)
    data = response.json()
    task_id = data["task"]["id"]

    try:
        assert data["success"] is True
        assert data["task"]["title"] == title
        assert data["task"]["projectId"] == api_project["id"]
    finally:
        task_api.delete_task(task_id)


@pytest.mark.api
def test_update_task(
    api_client: BaseApi, api_task: dict
) -> None:
    """Изменение названия задачи через API."""
    task_api = TaskApi(api_client)
    base_title = DataProvider().get_task_updated_title()
    new_title = f"{base_title} {fake.unique.word()}"

    response = task_api.update_task(api_task["id"], new_title)
    assert response.status_code == 200, (
        f"Задача не изменена: {response.status_code} {response.text}"
    )

    data = response.json()
    assert data["success"] is True, "В ответе success не True"
    assert data["task"]["title"] == new_title, (
        f"Ожидалось название '{new_title}', "
        f"получено '{data['task']['title']}'"
    )


@pytest.mark.api
def test_delete_task(
    api_client: BaseApi, api_task: dict
) -> None:
    """Удаление задачи через API."""
    task_api = TaskApi(api_client)
    response = task_api.delete_task(api_task["id"])
    assert response.status_code == 200
    assert response.json()["success"] is True
