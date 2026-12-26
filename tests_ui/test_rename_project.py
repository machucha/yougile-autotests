import uuid

import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import settings
from ui.login_page import LoginPage
from ui.project_page import ProjectsPage


@allure.title("Редактирование названия проекта")
@allure.story("UI: Редактирование проекта")
@pytest.mark.ui
def test_rename_project(
    driver: WebDriver,
    cleanup_project,
) -> None:
    """ID 169: Редактирование названия проекта."""
    old_name = "Организовать тайного Санту"
    new_name = "Подобрать подарки для коллег"
    prefix = f"SS{uuid.uuid4().hex[:4].upper()}"

    with allure.step("Открыть страницу входа и авторизоваться"):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(settings.login, settings.password)

    with allure.step("Открыть раздел «Моя компания»"):
        projects_page = ProjectsPage(driver)
        projects_page.open()

    with allure.step(f"Создать проект «{old_name}»"):
        projects_page.create_project(old_name, prefix)
        cleanup_project(old_name)

    with allure.step("Вернуться на список проектов"):
        projects_page.open()

    with allure.step(f"Переименовать проект в «{new_name}»"):
        projects_page.rename_project(old_name, new_name)
        cleanup_project(new_name)

    with allure.step(f"Проверить, что проект «{new_name}» отображается"):
        assert projects_page.is_project_present(new_name), (
            f"Проект «{new_name}» не отображается после переименования"
        )