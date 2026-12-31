from requests import Response
from api.base_api import BaseApi


class ProjectApi:
    """API-методы для работы с проектами."""

    def __init__(self, client: BaseApi) -> None:
        self._client = client

    def create_project(
        self, name: str, description: str = ""
    ) -> Response:
        body = {
            "name": name,
            "logo": {},
            "isPrivate": 0,
            "description": description,
        }
        return self._client.post("/tm/projects", json=body)

    def delete_project(self, project_id: int) -> Response:
        return self._client.delete(f"/tm/projects/{project_id}")