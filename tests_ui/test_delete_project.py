import uuid

import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import settings
from ui.login_page import LoginPage
from ui.project_page import ProjectsPage


@pytest.mark.ui
def test_delete_project(driver: WebDriver) -> None:
    """Удаление проекта."""
    project_name = "Новый проект"
    prefix = f"NEW{uuid.uuid4().hex[:4].upper()}"

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(settings.login, settings.password)

    projects_page = ProjectsPage(driver)
    projects_page.open()

    # 1. Создаём проект
    projects_page.create_project(project_name, prefix)

    # 2. Возвращаемся на список проектов
    projects_page.open()

    assert projects_page.is_project_present(project_name), (
        f"Предусловие не выполнено: проект «{project_name}» не найден"
    )

    # 3. Удаляем проект
    projects_page.delete_project(project_name)

    assert projects_page.is_project_absent(project_name), (
        f"Проект «{project_name}» всё ещё отображается после удаления"
    )