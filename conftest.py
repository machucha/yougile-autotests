import pytest
from api.client import YouGileClient
from config.settings import settings


@pytest.fixture(scope="session")
def api_client() -> YouGileClient:
    """Клиент без токена."""
    return YouGileClient()


@pytest.fixture(scope="session")
def api_token(api_client: YouGileClient) -> str:
    """Получаем API-ключ один раз за всю сессию тестов."""
    response = api_client.post(
        "/auth/keys",
        json={
            "login": settings.login,
            "password": settings.password,
            "companyId": settings.company_id,
        },
    )
    response.raise_for_status()
    key = response.json().get("key")
    assert key, "API-ключ не получен"
    api_client.set_token(key)
    return key


@pytest.fixture(scope="session")
def authorized_client(api_client: YouGileClient, api_token: str) -> YouGileClient:
    """Клиент с уже установленным токеном."""
    api_client.set_token(api_token)
    return api_client