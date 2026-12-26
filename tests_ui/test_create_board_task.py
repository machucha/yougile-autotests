import uuid

import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import settings
from ui.login_page import LoginPage
from ui.project_page import ProjectsPage


@allure.title("Создание задачи во вкладке «Доска»")
@allure.story("UI: Создание задачи")
@pytest.mark.ui
def test_create_board_task(
    driver: WebDriver,
    cleanup_project,
) -> None:
    """ID 170: Создание задачи во вкладке «Доска»."""
    project_name = "Сходить в кино"
    prefix = f"HR{uuid.uuid4().hex[:4].upper()}"
    task_name = "Начало сеанса в 18:00"

    with allure.step("Открыть страницу входа и авторизоваться"):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(settings.login, settings.password)

    with allure.step("Открыть раздел «Моя компания»"):
        projects_page = ProjectsPage(driver)
        projects_page.open()

    with allure.step(f"Создать проект «{project_name}»"):
        projects_page.create_project(project_name, prefix)
        cleanup_project(project_name)

    with allure.step(f"Открыть проект «{project_name}»"):
        projects_page.open_project(project_name)

    with allure.step(f"Создать задачу «{task_name}» на доске"):
        projects_page.create_task_on_board(task_name)

    with allure.step(f"Проверить, что задача «{task_name}» отображается"):
        assert projects_page.is_task_present(task_name), (
            f"Задача «{task_name}» не отображается на доске"
        )