from typing import Any

import requests
from requests import Response


class BaseApi:
    """Базовый клиент для работы с REST API."""

    def __init__(self, base_url: str, token: str) -> None:
        self._base_url = base_url.rstrip("/")
        self._session = requests.Session()
        self._session.headers.update(
            {
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "Accept": "application/json",
            }
        )

    def _url(self, endpoint: str) -> str:
        return f"{self._base_url}/{endpoint.lstrip('/')}"

    def get(self, endpoint: str, **kwargs: Any) -> Response:
        return self._session.get(self._url(endpoint), **kwargs)

    def post(self, endpoint: str, **kwargs: Any) -> Response:
        return self._session.post(self._url(endpoint), **kwargs)

    def patch(self, endpoint: str, **kwargs: Any) -> Response:
        return self._session.patch(self._url(endpoint), **kwargs)

    def delete(self, endpoint: str, **kwargs: Any) -> Response:
        return self._session.delete(self._url(endpoint), **kwargs)
