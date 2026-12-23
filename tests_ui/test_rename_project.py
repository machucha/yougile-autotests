import uuid

import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import settings
from ui.login_page import LoginPage
from ui.project_page import ProjectsPage


@pytest.mark.ui
def test_rename_project(driver: WebDriver) -> None:
    """Редактирование названия проекта."""
    old_name = "Провести встречу с менеджерами"
    new_name = "Провести собеседование"
    prefix = f"MTG{uuid.uuid4().hex[:4].upper()}"

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(settings.login, settings.password)

    projects_page = ProjectsPage(driver)
    projects_page.open()

    # Создаём проект самостоятельно
    projects_page.create_project(old_name, prefix)
    projects_page.open()

    assert projects_page.is_project_present(old_name), (
        f"Проект «{old_name}» не найден"
    )

    projects_page.rename_project(old_name, new_name)

    assert projects_page.is_project_present(new_name), (
        f"Проект «{new_name}» не отображается после переименования"
    )