import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from api.client import YouGileClient
from config.settings import settings


@pytest.fixture(scope="function")
def driver() -> webdriver.Chrome:  # type: ignore
    """Открывает Google Chrome и закрывает после теста."""
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options,
    )
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


@pytest.fixture(scope="session")
def api_client() -> YouGileClient:
    """Базовый API-клиент без токена."""
    return YouGileClient()


@pytest.fixture(scope="session")
def api_token(api_client: YouGileClient) -> str:
    """Получает API-ключ один раз за сессию."""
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
    """Клиент с установленным токеном."""
    api_client.set_token(api_token)
    return api_client