from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class ProjectsPage:
    """Страница раздела «Моя компания»."""

    ADD_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'cursor-pointer') and "
        ".//span[contains(text(), 'Добавить проект')]]",
    )
    PROJECT_WITH_TASKS = (
        By.CSS_SELECTOR,
        '[data-testid="menu-item-add-default-project"]',
    )
    NAME_FIELD = (
        By.CSS_SELECTOR,
        "input[placeholder*='Введите название проекта']",
    )
    RENAME_FIELD = (
        By.CSS_SELECTOR,
        "input[placeholder='Название проекта']",
    )
    PREFIX_FIELD = (
        By.CSS_SELECTOR,
        "div.w-220 input[type='text']",
    )
    ADD_PROJECT_BUTTON = (
        By.XPATH,
        "//div[@role='button' and "
        ".//div[contains(text(), 'Добавить проект с задачами')]]",
    )
    BOARD_TAB = (By.XPATH, "//*[contains(text(), 'Доска')]")
    ADD_TASK_BUTTON = (By.XPATH, "//*[contains(text(), 'Добавить задачу')]")
    TASK_NAME_FIELD = (
        By.XPATH,
        "//input[contains(@placeholder, 'Название задачи')] | "
        "//textarea[contains(@placeholder, 'Название задачи')]",
    )
    TASK_MENU_BUTTON = (
        By.CSS_SELECTOR,
        "[data-testid='board-task-menu']",
    )
    DELETE_TASK_ITEM = (
        By.CSS_SELECTOR,
        "[data-testid='menu-item-delete']",
    )
    DELETE_PROJECT_ITEM = (
        By.CSS_SELECTOR,
        "[data-testid='menu-item-remove']",
    )
    CONFIRM_DELETE_BUTTON = (
        By.XPATH,
        "//div[@role='button' and contains(., 'Удалить')]",
    )

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self) -> None:
        self.driver.get("https://ru.yougile.com/team/")

    def create_project(self, name: str, prefix: str) -> None:
        """Создаёт проект с задачами."""
        self.wait.until(
            EC.element_to_be_clickable(self.ADD_BUTTON)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(self.PROJECT_WITH_TASKS)
        ).click()

        name_field = self.wait.until(
            EC.element_to_be_clickable(self.NAME_FIELD)
        )
        name_field.send_keys(name)

        prefix_field = self.wait.until(
            EC.element_to_be_clickable(self.PREFIX_FIELD)
        )
        prefix_field.click()
        prefix_field.clear()

        self.wait.until(
            lambda driver: prefix_field.get_attribute("value") == ""
        )

        prefix_field.send_keys(prefix)

        self.wait.until(
            EC.element_to_be_clickable(self.ADD_PROJECT_BUTTON)
        ).click()

    def is_project_present(self, name: str) -> bool:
        """Проверяет, отображается ли проект с таким названием."""
        locator = (By.XPATH, f"//*[contains(text(), '{name}')]")
        return self.wait.until(
            EC.presence_of_element_located(locator)
        ) is not None

    def is_project_absent(self, name: str) -> bool:
        """Проверяет, что проект с таким названием отсутствует."""
        locator = (By.XPATH, f"//*[contains(text(), '{name}')]")
        return self.wait.until(
            EC.invisibility_of_element_located(locator)
        )

    def rename_project(self, old_name: str, new_name: str) -> None:
        """Переименовывает проект old_name в new_name."""
        menu_btn = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.CSS_SELECTOR,
                    "[data-testid='project-card-menu-button']",
                )
            )
        )
        self.driver.execute_script("arguments[0].click();", menu_btn)

        rename_item = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//*[contains(text(), 'Переименовать')]")
            )
        )
        rename_item.click()

        name_field = self.wait.until(
            EC.element_to_be_clickable(self.RENAME_FIELD)
        )
        name_field.clear()
        name_field.send_keys(new_name)

        save_btn = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//div[@role='button' and contains(., 'Сохранить')]",
                )
            )
        )
        save_btn.click()

    def open_project(self, project_name: str) -> None:
        """Открывает проект по его названию."""
        project_link = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, f"//*[contains(text(), '{project_name}')]")
            )
        )
        project_link.click()

    def create_task_on_board(self, task_name: str) -> None:
        """Создаёт задачу во вкладке «Доска»."""
        board_tab = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//*[contains(text(), 'Доска')]")
            )
        )
        board_tab.click()

        add_task_btn = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//span[contains(text(), 'Добавить задачу')]")
            )
        )
        add_task_btn.click()

        task_field = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.CSS_SELECTOR,
                    "textarea[placeholder*='Введите название задачи']",
                )
            )
        )
        task_field.send_keys(task_name)
        task_field.send_keys(Keys.ENTER)

    def is_task_present(self, task_name: str) -> bool:
        """Проверяет, отображается ли задача с таким названием."""
        locator = (By.XPATH, f"//*[contains(text(), '{task_name}')]")
        return self.wait.until(
            EC.presence_of_element_located(locator)
        ) is not None

    def is_task_absent(self, task_name: str) -> bool:
        """Проверяет, что задача с таким названием отсутствует."""
        locator = (By.XPATH, f"//*[contains(text(), '{task_name}')]")
        return self.wait.until(
            EC.invisibility_of_element_located(locator)
        )

    def delete_project(self, name: str) -> None:
        """Удаляет проект с указанным названием."""
        self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, f"//*[contains(text(), '{name}')]")
            )
        )

        menu_btn = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.CSS_SELECTOR,
                    "[data-testid='project-card-menu-button']",
                )
            )
        )
        self.driver.execute_script("arguments[0].click();", menu_btn)

        self.wait.until(
            EC.element_to_be_clickable(self.DELETE_PROJECT_ITEM)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(self.CONFIRM_DELETE_BUTTON)
        ).click()

    def delete_task(self, task_name: str) -> None:
        """Удаляет задачу с указанным названием."""
        self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, f"//*[contains(text(), '{task_name}')]")
            )
        )

        menu_btn = self.wait.until(
            EC.element_to_be_clickable(self.TASK_MENU_BUTTON)
        )
        menu_btn.click()

        delete_btn = self.wait.until(
            EC.element_to_be_clickable(self.DELETE_TASK_ITEM)
        )
        delete_btn.click()

        confirm_btn = self.wait.until(
            EC.element_to_be_clickable(self.CONFIRM_DELETE_BUTTON)
        )
        confirm_btn.click()