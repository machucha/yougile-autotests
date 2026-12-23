from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    """Страница входа в YouGile."""

    HEADER_LOGIN_BUTTON = (
        By.XPATH,
        "//a[@role='button' and contains(., 'Войти')]",
    )
    EMAIL_FIELD = (By.CSS_SELECTOR, "input[type='email']")
    PASSWORD_FIELD = (By.CSS_SELECTOR, "input[type='password']")
    SUBMIT_BUTTON = (
        By.XPATH,
        "//form[contains(@class, 'login-form')]"
        "//div[@role='button' and contains(., 'Войти')]",
    )

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self) -> None:
        self.driver.get("https://ru.yougile.com/")

    def login(self, email: str, password: str) -> None:
        """Выполняет авторизацию в YouGile."""
        header_btn = self.wait.until(
            EC.element_to_be_clickable(self.HEADER_LOGIN_BUTTON)
        )
        header_btn.click()

        email_field = self.wait.until(
            EC.element_to_be_clickable(self.EMAIL_FIELD)
        )
        email_field.send_keys(email)

        password_field = self.wait.until(
            EC.element_to_be_clickable(self.PASSWORD_FIELD)
        )
        password_field.send_keys(password)

        submit_btn = self.wait.until(
            EC.element_to_be_clickable(self.SUBMIT_BUTTON)
        )
        submit_btn.click()

        # Ждём, пока форма авторизации исчезнет
        self.wait.until(
            EC.invisibility_of_element_located(self.EMAIL_FIELD)
        )