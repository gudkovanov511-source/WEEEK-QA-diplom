from requests import Response
from api.base_api import BaseApi


class BoardApi:
    """API-методы для работы с досками."""

    def __init__(self, client: BaseApi) -> None:
        self._client = client

    def create_board(self, name: str, project_id: int) -> Response:
        body = {"name": name, "projectId": project_id}
        return self._client.post("/tm/boards", json=body)

    def delete_board(self, board_id: int) -> Response:
        return self._client.delete(f"/tm/boards/{board_id}")
