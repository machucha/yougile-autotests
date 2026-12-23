import uuid

import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import settings
from ui.login_page import LoginPage
from ui.project_page import ProjectsPage


@pytest.mark.ui
def test_create_board_task(driver: WebDriver) -> None:
    """Создание задачи во вкладке «Доска»."""
    project_name = "Сходить в кино"
    prefix = f"HR{uuid.uuid4().hex[:4].upper()}"
    task_name = "Начало сеанса в 18:00"

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(settings.login, settings.password)

    projects_page = ProjectsPage(driver)
    projects_page.open()

    # Создаём проект
    projects_page.create_project(project_name, prefix)
    assert projects_page.is_project_present(project_name), "Проект не создан"

    # Открываем проект и создаём задачу на доске
    projects_page.open_project(project_name)
    projects_page.create_task_on_board(task_name)

    assert projects_page.is_task_present(task_name), (
        f"Задача «{task_name}» не отображается на доске"
    )