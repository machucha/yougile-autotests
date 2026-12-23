import uuid

import pytest

from api.client import YouGileClient


@pytest.mark.api
def test_update_nonexistent_project(authorized_client: YouGileClient) -> None:
    """Негативный тест: изменение несуществующего проекта — 404."""
    fake_id = str(uuid.uuid4())

    response = authorized_client.put(
        f"/projects/{fake_id}",
        json={"title": "Несуществующий проект"},
    )

    assert response.status_code == 404