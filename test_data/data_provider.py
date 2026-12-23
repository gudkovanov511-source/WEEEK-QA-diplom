import json
from pathlib import Path
from typing import Any, Dict


class DataProvider:
    """Читает тестовые данные из test_data.json и отдаёт их через методы."""

    def __init__(self, file_name: str = "test_data.json") -> None:
        self._path: Path = Path(__file__).parent / file_name
        with open(self._path, "r", encoding="utf-8") as file:
            self._data: Dict[str, Any] = json.load(file)

    def get_project_name(self) -> str:
        return self._data["project"]["create_name"]

    def get_project_updated_name(self) -> str:
        return self._data["project"]["updated_name"]

    def get_board_name(self) -> str:
        return self._data["board"]["create_name"]

    def get_board_updated_name(self) -> str:
        return self._data["board"]["updated_name"]

    def get_task_title(self) -> str:
        return self._data["task"]["create_title"]

    def get_task_updated_title(self) -> str:
        return self._data["task"]["updated_title"]
