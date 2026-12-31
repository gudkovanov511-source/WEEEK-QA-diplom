import allure
from requests import Response
from api.base_api import BaseApi


class ProjectApi:
    """API-методы для работы с проектами."""

    def __init__(self, client: BaseApi) -> None:
        self._client = client

    @allure.step("API: создание проекта {name}")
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

    @allure.step("API: удаление проекта {project_id}")
    def delete_project(self, project_id: int) -> Response:
        return self._client.delete(f"/tm/projects/{project_id}")
