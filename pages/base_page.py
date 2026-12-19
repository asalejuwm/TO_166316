"""Bazowa klasa Page Object z jawnym oczekiwaniem WebDriverWait."""
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait

Locator = tuple[str, str]


class BasePage:
    """Wspólne operacje na elementach strony."""

    def __init__(self, driver: WebDriver, timeout: int = 10) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def _find_visible(self, locator: Locator) -> WebElement:
        """Czeka na widoczność elementu i zwraca go."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def _find_clickable(self, locator: Locator) -> WebElement:
        """Czeka aż element będzie klikalny i zwraca go."""
        return self.wait.until(EC.element_to_be_clickable(locator))

    def _click(self, locator: Locator) -> None:
        """Klika wskazany element po upewnieniu się, że jest klikalny."""
        self._find_clickable(locator).click()

    def _type(self, locator: Locator, text: str) -> None:
        """Czyści pole tekstowe i wpisuje podany tekst."""
        element = self._find_visible(locator)
        element.clear()
        if text:
            element.send_keys(text)

    def _get_text(self, locator: Locator) -> str:
        """Zwraca tekst widocznego elementu."""
        return self._find_visible(locator).text.strip()

    def _select_by_value(self, locator: Locator, value: str) -> None:
        """Wybiera opcję z listy rozwijanej <select> po atrybucie value."""
        element = self._find_visible(locator)
        Select(element).select_by_value(value)

    def current_url(self) -> str:
        """Zwraca bieżący adres URL."""
        return self.driver.current_url