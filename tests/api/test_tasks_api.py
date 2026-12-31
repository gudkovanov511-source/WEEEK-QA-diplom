import pytest
import allure
from faker import Faker
from api.base_api import BaseApi
from api.task_api import TaskApi
from test_data.data_provider import DataProvider

fake = Faker("ru_RU")


@allure.epic("Weeek API")
@allure.feature("Управление задачами")
@allure.story("Создание задачи")
@allure.title("Создание задачи в проекте через API")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.api
def test_create_task(
    api_client: BaseApi, api_project: dict
) -> None:
    """Создание задачи в проекте через API."""
    task_api = TaskApi(api_client)
    base_title = DataProvider().get_task_title()
    title = f"{base_title} {fake.unique.word()}"

    with allure.step(f"Создать задачу '{title}' "
                     f"в проекте {api_project['id']}"):
        response = task_api.create_task(title, api_project["id"])

    with allure.step("Проверить код ответа сервера"):
        assert response.status_code in (200, 201), (
            f"Ожидался код 200 или 201, получен {response.status_code}"
        )

    data = response.json()
    task_id = data["task"]["id"]

    try:
        with allure.step("Проверить поле success в ответе"):
            assert data["success"] is True, f"success != True, ответ: {data}"

        with allure.step(f"Проверить название {title} созданной задачи"):
            assert data["task"]["title"] == title, (
                f"Название в ответе '{data['task']['title']}' "
                f"не совпадает с отправленным '{title}'"
            )

        with allure.step("Проверить привязку задачи к проекту"):
            assert data["task"]["projectId"] == api_project["id"], (
                f"Задача привязана к проекту {data['task']['projectId']}, "
                f"ожидался {api_project['id']}"
            )
    finally:
        with allure.step(f"Удалить задачу {task_id} после теста"):
            task_api.delete_task(task_id)


@allure.epic("Weeek API")
@allure.feature("Управление задачами")
@allure.story("Изменение задачи")
@allure.title("Изменение названия задачи через API")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.api
def test_update_task(
    api_client: BaseApi, api_task: dict
) -> None:
    """Изменение названия задачи через API."""
    task_api = TaskApi(api_client)
    base_title = DataProvider().get_task_updated_title()
    new_title = f"{base_title} {fake.unique.word()}"

    with allure.step(f"Обновить название задачи {api_task['id']} "
                     f"на '{new_title}'"):
        response = task_api.update_task(api_task["id"], new_title)

    with allure.step("Проверить код ответа сервера"):
        assert response.status_code == 200, (
            f"Задача не изменена: {response.status_code} {response.text}"
        )

    with allure.step("Проверить поле success в ответе"):
        data = response.json()
        assert data["success"] is True, "В ответе success не True"

    with allure.step("Проверить новое название задачи в ответе"):
        assert data["task"]["title"] == new_title, (
            f"Ожидалось название '{new_title}', "
            f"получено '{data['task']['title']}'"
        )


@allure.epic("Weeek API")
@allure.feature("Управление задачами")
@allure.story("Удаление задачи")
@allure.title("Удаление задачи через API по идентификатору")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.api
def test_delete_task(
    api_client: BaseApi, api_task: dict
) -> None:
    """Удаление задачи через API."""
    task_api = TaskApi(api_client)
    response = task_api.delete_task(api_task["id"])
    with allure.step("Проверить код ответа сервера"):
        assert response.status_code == 200, (
            f"Ожидался код 200, получен {response.status_code}."
            f" Ответ: {response.text}"
        )

    with allure.step("Проверить поле success в ответе"):
        assert response.json()["success"] is True, "success != True,"
        f" ответ: {response.text}"
