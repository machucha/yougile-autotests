import uuid

import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import settings
from ui.login_page import LoginPage
from ui.project_page import ProjectsPage


@allure.title("Удаление задачи")
@allure.story("UI: Удаление задачи")
@pytest.mark.ui
def test_delete_task(
    driver: WebDriver,
    cleanup_project,
) -> None:
    """ID 173: Удаление задачи."""
    project_name = "Запись к врачу"
    prefix = f"DOC{uuid.uuid4().hex[:4].upper()}"
    task_name = "Дата приёма 25.12.2026"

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

    with allure.step(f"Создать задачу «{task_name}»"):
        projects_page.create_task_on_board(task_name)

    with allure.step(f"Проверить, что задача «{task_name}» существует"):
        assert projects_page.is_task_present(task_name), (
            f"Предусловие не выполнено: задача «{task_name}» не найдена"
        )

    with allure.step(f"Удалить задачу «{task_name}»"):
        projects_page.delete_task(task_name)

    with allure.step(f"Проверить, что задача «{task_name}» исчезла"):
        assert projects_page.is_task_absent(task_name), (
            f"Задача «{task_name}» всё ещё отображается после удаления"
        )