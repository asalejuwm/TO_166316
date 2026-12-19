"""Page Object dla katalogu produktów SauceDemo."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class InventoryPage(BasePage):
    """Reprezentuje widok katalogu produktów po zalogowaniu."""

    TITLE: Locator = (By.CSS_SELECTOR, "[data-test='title']")
    BURGER_MENU_BUTTON: Locator = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK: Locator = (By.ID, "logout_sidebar_link")
    INVENTORY_LIST: Locator = (By.CSS_SELECTOR, "[data-test='inventory-list']")
    SORT_SELECT: Locator = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    CART_BADGE: Locator = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    CART_LINK: Locator = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")

    def is_loaded(self) -> bool:
        """Sprawdza, czy katalog produktów jest widoczny."""
        return (
            self._find_visible(self.INVENTORY_LIST).is_displayed()
            and self._get_text(self.TITLE) == "Products"
        )

    def logout(self) -> None:
        """Otwiera menu boczne i klika przycisk wylogowania."""
        self._click(self.BURGER_MENU_BUTTON)
        self._click(self.LOGOUT_LINK)

    def sort_by(self, option_value: str) -> None:
        """Zmienia sortowanie produktów po wartości atrybutu value."""
        self._select_by_value(self.SORT_SELECT, option_value)

    def get_cart_badge_count(self) -> int:
        """Zwraca liczbę z licznika koszyka lub 0, gdy badge nie jest widoczny."""
        elements = self.driver.find_elements(*self.CART_BADGE)
        if not elements or not elements[0].is_displayed():
            return 0
        return int(elements[0].text.strip())

    def refresh_page(self) -> None:
        """Odświeża bieżący widok katalogu."""
        self.driver.refresh()
        self.wait.until(lambda d: self.is_loaded())