from requests import Response
from api.base_api import BaseApi


class TaskApi:
    """API-методы для работы с задачами."""

    def __init__(self, client: BaseApi) -> None:
        self._client = client

    def create_task(self, title: str, project_id: int) -> Response:
        body = {
            "title": title,
            "locations": [
                {"projectId": project_id, "boardColumnId": None}
            ],
        }
        return self._client.post("/tm/tasks", json=body)

    def update_task(self, task_id: int, title: str) -> Response:
        return self._client.put(
            f"/tm/tasks/{task_id}", json={"title": title}
        )

    def delete_task(self, task_id: int) -> Response:
        return self._client.delete(f"/tm/tasks/{task_id}")
