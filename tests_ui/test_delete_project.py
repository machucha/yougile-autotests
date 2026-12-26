import uuid

import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import settings
from ui.login_page import LoginPage
from ui.project_page import ProjectsPage


@allure.title("Удаление проекта")
@allure.story("UI: Удаление проекта")
@pytest.mark.ui
def test_delete_project(
    driver: WebDriver,
    cleanup_project,
) -> None:
    """ID 174: Удаление проекта."""
    project_name = "Поставить ёлку"
    prefix = f"TREE{uuid.uuid4().hex[:4].upper()}"
    task_name = "Купить её в магазине"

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

    with allure.step("Вернуться на список проектов"):
        projects_page.open()

    with allure.step(f"Удалить проект «{project_name}»"):
        projects_page.delete_project(project_name)

    with allure.step(f"Проверить, что проект «{project_name}» исчез"):
        assert projects_page.is_project_absent(project_name), (
            f"Проект «{project_name}» всё ещё отображается после удаления"
        )