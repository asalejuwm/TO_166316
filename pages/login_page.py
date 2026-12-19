"""Page Object dla strony logowania SauceDemo."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class LoginPage(BasePage):
    """Reprezentuje formularz logowania na stronie głównej."""

    USERNAME_INPUT: Locator = (By.ID, "user-name")
    PASSWORD_INPUT: Locator = (By.ID, "password")
    LOGIN_BUTTON: Locator = (By.ID, "login-button")
    ERROR_MESSAGE: Locator = (By.CSS_SELECTOR, "[data-test='error']")

    def login_as(self, username: str, password: str) -> None:
        """Wypełnia dane logowania i klika przycisk Login."""
        self._type(self.USERNAME_INPUT, username)
        self._type(self.PASSWORD_INPUT, password)
        self._click(self.LOGIN_BUTTON)

    def get_error_message(self) -> str:
        """Zwraca treść komunikatu błędu wyświetlanego w formularzu."""
        return self._get_text(self.ERROR_MESSAGE)

    def is_login_button_visible(self) -> bool:
        """Sprawdza, czy przycisk logowania jest widoczny."""
        return self._find_visible(self.LOGIN_BUTTON).is_displayed()