import uuid

import allure
import pytest

from api.client import YouGileClient


@allure.title("API: Создание проекта")
@allure.story("API: Проекты")
@pytest.mark.api
def test_create_project(authorized_client: YouGileClient) -> None:
    """Позитивный тест: создание проекта."""
    title = f"Заняться вайбкодингом {uuid.uuid4().hex[:6]}"
    payload = {"title": title}

    with allure.step(f"Отправить POST /projects с title = «{title}»"):
        response = authorized_client.post("/projects", json=payload)

    with allure.step("Проверить статус-код 201 и наличие id"):
        assert response.status_code == 201
        body = response.json()
        assert "id" in body
        project_id = body["id"]

    with allure.step("Удалить созданный проект"):
        delete_resp = authorized_client.put(
        f"/projects/{project_id}",
        json={"deleted": True},
    )
    assert delete_resp.status_code == 200