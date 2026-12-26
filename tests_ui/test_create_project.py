import uuid

import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import settings
from ui.login_page import LoginPage
from ui.project_page import ProjectsPage


@allure.title("Создание проекта «Провести встречу с менеджерами»")
@allure.story("UI: Создание проекта")
@pytest.mark.ui
def test_create_project_with_managers_meeting(
    driver: WebDriver,
    cleanup_project,
) -> None:
    """Создание проекта «Провести встречу с менеджерами»."""
    project_name = "Провести встречу с менеджерами"
    prefix = f"MTG{uuid.uuid4().hex[:4].upper()}"

    with allure.step("Открыть страницу входа и авторизоваться"):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(settings.login, settings.password)

    with allure.step("Открыть раздел «Моя компания»"):
        projects_page = ProjectsPage(driver)
        projects_page.open()

    with allure.step(f"Создать проект «{project_name}» с префиксом {prefix}"):
        projects_page.create_project(project_name, prefix)
        cleanup_project(project_name)

    with allure.step(f"Проверить, что проект «{project_name}» отображается"):
        assert projects_page.is_project_present(project_name), (
            f"Проект «{project_name}» не отображается после создания"
        )