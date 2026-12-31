
import pytest
from faker import Faker
from api.base_api import BaseApi
from api.board_api import BoardApi
from test_data.data_provider import DataProvider

fake = Faker("ru_RU")


@pytest.mark.api
def test_create_board(
    api_client: BaseApi, api_project: dict
) -> None:
    """Создание доски в проекте через API."""
    board_api = BoardApi(api_client)
    base_name = DataProvider().get_board_name()
    name = f"{base_name} {fake.unique.word()}"

    response = board_api.create_board(name, api_project["id"])
    assert response.status_code in (200, 201)
    data = response.json()
    board_id = data["board"]["id"]

    try:
        assert data["success"] is True
        assert data["board"]["name"] == name
        assert data["board"]["projectId"] == api_project["id"]
    finally:
        board_api.delete_board(board_id)


@pytest.mark.api
def test_delete_board(
    api_client: BaseApi, api_board: dict
) -> None:
    """Удаление доски через API."""
    board_api = BoardApi(api_client)
    response = board_api.delete_board(api_board["id"])
    assert response.status_code == 200
    assert response.json()["success"] is True
