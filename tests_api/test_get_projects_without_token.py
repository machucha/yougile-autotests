import pytest

from api.client import YouGileClient


@pytest.mark.api
def test_get_projects_without_token() -> None:
    """Негативный тест: запрос без токена — 401 Unauthorized."""
    client = YouGileClient()  # клиент без токена
    response = client.get("/projects")

    assert response.status_code == 401