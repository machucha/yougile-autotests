from typing import Callable

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from api.client import YouGileClient
from config.settings import settings
from ui.project_page import ProjectsPage


@pytest.fixture(scope="function")
def driver() -> webdriver.Chrome:  # type: ignore
    """Открывает Google Chrome и закрывает после теста."""
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--log-level=3")
    options.add_argument("--disable-logging")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options,
    )
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def cleanup_project(driver: webdriver.Chrome) -> Callable[[str], None]:
    created_projects: list[str] = []

    def register(project_name: str) -> None:
        created_projects.append(project_name)

    yield register

    print("\n=== TEARDOWN cleanup_project ===")
    print("Проекты для удаления:", created_projects)

    if created_projects:
        projects_page = ProjectsPage(driver)
        projects_page.open()

        for project_name in created_projects:
            present = projects_page.is_project_present(project_name)
            print(f"Проект «{project_name}» найден: {present}")
            if present:
                print(f"Удаляем «{project_name}»")
                projects_page.delete_project(project_name)
                print(f"Проект «{project_name}» удалён")
                
                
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
def authorized_client(
    api_client: YouGileClient,
    api_token: str,
) -> YouGileClient:
    """Клиент с установленным токеном."""
    api_client.set_token(api_token)
    return api_client

@pytest.fixture(scope="function")
def project_cleanup(authorized_client: YouGileClient):
    """Фикстура для удаления проекта после теста через API."""
    created_ids: list[str] = []

    def register(project_id: str) -> None:
        created_ids.append(project_id)

    yield register

    for project_id in created_ids:
        authorized_client.put(
            f"/projects/{project_id}",
            json={"deleted": True},
        )