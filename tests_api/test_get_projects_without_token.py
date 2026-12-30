import allure
import pytest

from api.client import YouGileClient


@allure.title("API: Получение проектов без токена (401)")
@allure.story("API: Негативные проверки")
@pytest.mark.api
def test_get_projects_without_token() -> None:
    """Негативный тест: запрос без токена — 401 Unauthorized."""
    with allure.step("Создать клиент без токена и отправить GET /projects"):
        client = YouGileClient()
        response = client.get("/projects")

    with allure.step("Проверить статус-код 401"):
        assert response.status_code == 401