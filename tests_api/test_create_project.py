import uuid

import pytest

from api.client import YouGileClient


@pytest.mark.api
def test_create_project(authorized_client: YouGileClient) -> None:
    """Позитивный тест: создание проекта."""
    title = f"Заняться вайбкодингом {uuid.uuid4().hex[:6]}"
    payload = {"title": title}

    response = authorized_client.post("/projects", json=payload)

    assert response.status_code == 201
    body = response.json()
    assert "id" in body