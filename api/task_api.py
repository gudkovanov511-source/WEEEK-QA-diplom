import allure
from requests import Response
from api.base_api import BaseApi


class TaskApi:
    """API-методы для работы с задачами."""

    def __init__(self, client: BaseApi) -> None:
        self._client = client

    @allure.step("API: создание задачи {title} в проекте {project_id}")
    def create_task(self, title: str, project_id: int) -> Response:
        body = {
            "title": title,
            "locations": [
                {"projectId": project_id, "boardColumnId": None}
            ],
        }
        return self._client.post("/tm/tasks", json=body)

    @allure.step("API: изменение задачи {task_id} → {title}")
    def update_task(self, task_id: int, title: str) -> Response:
        return self._client.put(
            f"/tm/tasks/{task_id}", json={"title": title}
        )

    @allure.step("API: удаление задачи {task_id}")
    def delete_task(self, task_id: int) -> Response:
        return self._client.delete(f"/tm/tasks/{task_id}")
