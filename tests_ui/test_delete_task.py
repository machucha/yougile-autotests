import uuid

import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import settings
from ui.login_page import LoginPage
from ui.project_page import ProjectsPage


@pytest.mark.ui
def test_delete_task(driver: WebDriver) -> None:
    """Удаление задачи."""
    project_name = "Прочитать Книгу"
    prefix = f"BK{uuid.uuid4().hex[:4].upper()}"
    task_name = "Начать с 12 главы"

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(settings.login, settings.password)

    projects_page = ProjectsPage(driver)
    projects_page.open()

    # 1. Создаём проект и задачу
    projects_page.create_project(project_name, prefix)
    projects_page.open_project(project_name)
    projects_page.create_task_on_board(task_name)

    assert projects_page.is_task_present(task_name), (
        f"Предусловие не выполнено: задача «{task_name}» не найдена"
    )

    # 2. Удаляем задачу
    projects_page.delete_task(task_name)

    assert projects_page.is_task_absent(task_name), (
        f"Задача «{task_name}» всё ещё отображается после удаления"
    )