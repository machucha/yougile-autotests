import uuid

import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import settings
from ui.login_page import LoginPage
from ui.project_page import ProjectsPage


@pytest.mark.ui
def test_create_project_with_managers_meeting(driver: WebDriver) -> None:
    """Создание проекта «Провести встречу с менеджерами»."""
    project_name = "Провести встречу с менеджерами"
    prefix = f"MTG{uuid.uuid4().hex[:4].upper()}"

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(settings.login, settings.password)

    projects_page = ProjectsPage(driver)
    projects_page.open()
    projects_page.create_project(project_name, prefix)

    assert projects_page.is_project_present(project_name), (
        f"Проект «{project_name}» не отображается после создания"
    )