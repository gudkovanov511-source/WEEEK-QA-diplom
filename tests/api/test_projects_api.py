import os
import pytest
import allure
from faker import Faker
from api.base_api import BaseApi
from api.project_api import ProjectApi
from test_data.data_provider import DataProvider

fake = Faker("ru_RU")


@allure.epic("Weeek API")
@allure.feature("Управление проектами")
@allure.story("Создание проекта")
@allure.title("Создание проекта через API и проверка полей ответа")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.api
def test_create_project(api_client: BaseApi) -> None:
    """Создание проекта через API."""
    project_api = ProjectApi(api_client)
    base_name = DataProvider().get_project_name()
    name = f"{base_name} {fake.unique.word()}"

    with allure.step("Отправить запрос на создание проекта"):
        response = project_api.create_project(name)

    with allure.step("Проверить код ответа сервера"):
        assert response.status_code in (200, 201)
    data = response.json()
    project_id = data["project"]["id"]

    try:
        with allure.step("Проверить поле success в ответе"):
            assert data["success"] is True, (
                f"success=False, ответ: {data}"
            )

        with allure.step("Проверить имя созданного проекта"):
            assert data["project"]["name"] == name, (
                f"Имя в ответе '{data['project']['name']}' "
                f"не совпадает с отправленным '{name}'"
            )
    finally:
        with allure.step(f"Удалить проект {project_id} после теста"):
            project_api.delete_project(project_id)


@allure.epic("Weeek API")
@allure.feature("Управление проектами")
@allure.story("Удаление проекта")
@allure.title("Удаление проекта через API по идентификатору")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.api
def test_delete_project(
    api_client: BaseApi, api_project: dict
) -> None:
    """Удаление проекта через API."""
    project_api = ProjectApi(api_client)
    with allure.step("Отправить запрос на создание проекта"):
        response = project_api.delete_project(api_project["id"])
    with allure.step("Проверить код ответа сервера"):
        assert response.status_code == 200
    with allure.step("Проверить поле success в ответе"):
        assert response.json()["success"] is True


@allure.epic("Weeek API")
@allure.feature("Авторизация API")
@allure.story("Невалидный токен")
@allure.title("Создание проекта с невалидным токеном возвращает 401")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.api
def test_create_project_invalid_token() -> None:
    """Невалидный токен — ожидаем 401."""
    with allure.step("Создать клиент с невалидным токеном"):
        base_url = os.getenv("WEEEK_API_BASE_URL")
        invalid_client = BaseApi(
            base_url=base_url, token="invalid_token"
        )
        project_api = ProjectApi(invalid_client)
    with allure.step("Отправить запрос на создание проекта "
                     "с невалидным токеном"):
        response = project_api.create_project("Проект с невалидным токеном")
    with allure.step("Проверить, что сервер вернул 401 Unauthorized"):
        assert response.status_code == 401


@allure.epic("Weeek API")
@allure.feature("Управление проектами")
@allure.story("Негативные проверки")
@allure.title("Удаление несуществующего проекта возвращает 404")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.api
def test_delete_nonexistent_project(api_client: BaseApi) -> None:
    """Удаление несуществующего проекта — ожидаем 404."""
    project_api = ProjectApi(api_client)
    with allure.step("Отправить запрос на удаление несуществующего проекта"):
        response = project_api.delete_project(999999999)

    with allure.step("Проверить, что сервер вернул 404 Not Found"):
        assert response.status_code == 404, (
            f"Ожидался код 404, получен {response.status_code}."
            f" Ответ: {response.text}"
        )
