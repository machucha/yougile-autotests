import pytest

from api.client import YouGileClient


@pytest.mark.api
def test_get_projects_list(authorized_client: YouGileClient) -> None:
    """Позитивный тест: получение списка проектов."""
    response = authorized_client.get("/projects")

    assert response.status_code == 200
    body = response.json()

    assert "content" in body
    assert isinstance(body["content"], list)