import uuid

import allure
import pytest

from api.client import YouGileClient


@allure.title("API: Изменение несуществующего проекта (404)")
@allure.story("API: Негативные проверки")
@pytest.mark.api
def test_update_nonexistent_project(
    authorized_client: YouGileClient,
) -> None:
    """Негативный тест: изменение несуществующего проекта — 404."""
    fake_id = str(uuid.uuid4())

    with allure.step(f"Отправить PUT /projects/{fake_id}"):
        response = authorized_client.put(
            f"/projects/{fake_id}",
            json={"title": "Несуществующий проект"},
        )

    with allure.step("Проверить статус-код 404"):
        assert response.status_code == 404