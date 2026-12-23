import requests

from config.settings import settings


class YouGileClient:
    """Простой клиент для работы с YouGile API."""

    def __init__(self, api_url: str | None = None) -> None:
        self.api_url = (api_url or settings.api_url).rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json",
        })

    def set_token(self, token: str) -> None:
        """Добавляет API-ключ в заголовки всех запросов."""
        self.session.headers["Authorization"] = f"Bearer {token}"

    def get(
        self,
        endpoint: str,
        params: dict | None = None,
    ) -> requests.Response:
        return self.session.get(
            f"{self.api_url}{endpoint}",
            params=params,
        )

    def post(
        self,
        endpoint: str,
        json: dict | None = None,
    ) -> requests.Response:
        return self.session.post(
            f"{self.api_url}{endpoint}",
            json=json,
        )

    def put(
        self,
        endpoint: str,
        json: dict | None = None,
    ) -> requests.Response:
        return self.session.put(
            f"{self.api_url}{endpoint}",
            json=json,
        )

    def delete(self, endpoint: str) -> requests.Response:
        return self.session.delete(f"{self.api_url}{endpoint}")