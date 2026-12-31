
import pytest
import allure
from faker import Faker
from api.base_api import BaseApi
from api.board_api import BoardApi
from test_data.data_provider import DataProvider

fake = Faker("ru_RU")


@allure.epic("Weeek API")
@allure.feature("Управление досками")
@allure.story("Создание доски")
@allure.title("Создание доски в проекте через API")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.api
def test_create_board(
    api_client: BaseApi, api_project: dict
) -> None:
    """Создание доски в проекте через API."""
    board_api = BoardApi(api_client)
    base_name = DataProvider().get_board_name()
    name = f"{base_name} {fake.unique.word()}"

    with allure.step(f"Создать доску '{name}' в проекте {api_project['id']}"):
        response = board_api.create_board(name, api_project["id"])

    with allure.step("Проверить код ответа сервера"):
        assert response.status_code in (200, 201), (
            f"Ожидался код 200 или 201, получен {response.status_code}"
        )

    data = response.json()
    board_id = data["board"]["id"]

    try:
        with allure.step("Проверить поле success в ответе"):
            assert data["success"] is True, f"success != True, ответ: {data}"

        with allure.step(f"Проверить '{name}' созданной доски"):
            assert data["board"]["name"] == name, (
                f"Имя в ответе '{data['board']['name']}' "
                f"не совпадает с отправленным '{name}'"
            )

        with allure.step("Проверить привязку доски к проекту"):
            assert data["board"]["projectId"] == api_project["id"], (
                f"Доска привязана к проекту {data['board']['projectId']}, "
                f"ожидался {api_project['id']}"
            )
    finally:
        with allure.step(f"Удалить доску {board_id} после теста"):
            board_api.delete_board(board_id)


@allure.epic("Weeek API")
@allure.feature("Управление досками")
@allure.story("Удаление доски")
@allure.title("Удаление доски через API по идентификатору")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.api
def test_delete_board(
    api_client: BaseApi, api_board: dict
) -> None:
    """Удаление доски через API."""
    board_api = BoardApi(api_client)
    response = board_api.delete_board(api_board["id"])
    with allure.step("Проверить код ответа сервера"):
        assert response.status_code == 200, (
            f"Ожидался код 200, получен {response.status_code}."
            f" Ответ: {response.text}"
        )

    with allure.step("Проверить поле success в ответе"):
        assert response.json()["success"] is True, "success != True,"
        f" ответ: {response.text}"
