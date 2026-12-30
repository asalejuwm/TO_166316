"""Page Object dla widoku szczegółów produktu SauceDemo."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class ProductDetailPage(BasePage):
    """Reprezentuje widok szczegółów produktu (/inventory-item.html)."""

    ITEM_NAME: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_DESC: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item-desc']")
    ITEM_PRICE: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    BACK_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='back-to-products']")
    ADD_TO_CART_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='add-to-cart']")

    def get_details(self) -> dict[str, str]:
        """Zwraca słownik z nazwą, opisem i ceną produktu."""
        return {
            "name": self._get_text(self.ITEM_NAME),
            "desc": self._get_text(self.ITEM_DESC),
            "price": self._get_text(self.ITEM_PRICE),
        }

    def add_to_cart(self) -> None:
        """Dodaje produkt do koszyka z widoku szczegółów."""
        self._click(self.ADD_TO_CART_BUTTON)

    def go_back_to_products(self) -> None:
        """Wraca do katalogu produktów przyciskiem Back to products."""
        self._click(self.BACK_BUTTON)
        self.wait.until(lambda d: "/inventory.html" in d.current_url)