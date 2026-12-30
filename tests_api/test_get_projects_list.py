import allure
import pytest

from api.client import YouGileClient


@allure.title("API: Получение списка проектов")
@allure.story("API: Проекты")
@pytest.mark.api
def test_get_projects_list(authorized_client: YouGileClient) -> None:
    """Позитивный тест: получение списка проектов."""
    with allure.step("Отправить GET /projects"):
        response = authorized_client.get("/projects")

    with allure.step("Проверить статус-код 200 и структуру ответа"):
        assert response.status_code == 200
        body = response.json()
        assert "content" in body
        assert isinstance(body["content"], list)