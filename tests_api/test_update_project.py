import uuid

import allure
import pytest

from api.client import YouGileClient


@allure.title("API: Изменение названия проекта")
@allure.story("API: Проекты")
@pytest.mark.api
def test_update_project(authorized_client: YouGileClient) -> None:
    """Позитивный тест: изменение названия проекта."""
    with allure.step("Создать проект"):
        create_resp = authorized_client.post(
            "/projects",
            json={"title": f"Заняться вайбкодингом {uuid.uuid4().hex[:6]}"},
        )
        assert create_resp.status_code == 201
        project_id = create_resp.json()["id"]

    new_title = f"Провести курс по вайбкодингу {uuid.uuid4().hex[:6]}"

    with allure.step(f"Отправить PUT /projects/{project_id} с новым названием"):
        update_resp = authorized_client.put(
            f"/projects/{project_id}",
            json={"title": new_title},
        )
        assert update_resp.status_code == 200

    with allure.step("Проверить, что название изменилось"):
        get_resp = authorized_client.get(f"/projects/{project_id}")
        assert get_resp.status_code == 200
        assert get_resp.json()["title"] == new_title

    with allure.step("Удалить созданный проект"):
        delete_resp = authorized_client.put(
        f"/projects/{project_id}",
        json={"deleted": True},
    )
    assert delete_resp.status_code == 200