import uuid

import pytest

from api.client import YouGileClient


@pytest.mark.api
def test_update_project(authorized_client: YouGileClient) -> None:
    """Позитивный тест: изменение названия проекта."""
    # Создаём проект
    create_resp = authorized_client.post(
        "/projects",
        json={"title": f"Заняться вайбкодингом {uuid.uuid4().hex[:6]}"},
    )
    assert create_resp.status_code == 201
    project_id = create_resp.json()["id"]

    # Изменяем название
    new_title = f"Посмотреть обучающее видео {uuid.uuid4().hex[:6]}"
    update_resp = authorized_client.put(
        f"/projects/{project_id}",
        json={"title": new_title},
    )
    assert update_resp.status_code == 200

    # Проверяем, что название действительно изменилось
    get_resp = authorized_client.get(f"/projects/{project_id}")
    assert get_resp.status_code == 200
    assert get_resp.json()["title"] == new_title