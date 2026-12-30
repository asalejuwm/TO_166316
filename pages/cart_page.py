"""Page Object dla koszyka zakupowego SauceDemo."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class CartPage(BasePage):
    """Reprezentuje widok koszyka (/cart.html)."""

    TITLE: Locator = (By.CSS_SELECTOR, "[data-test='title']")
    CART_LIST: Locator = (By.CSS_SELECTOR, "[data-test='cart-list']")
    CART_ITEM: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    ITEM_NAME: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    CONTINUE_SHOPPING_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='continue-shopping']")
    CHECKOUT_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='checkout']")

    def is_loaded(self) -> bool:
        """Sprawdza, czy widok koszyka jest załadowany."""
        return (
            self._find_visible(self.CART_LIST).is_displayed()
            and self._get_text(self.TITLE) == "Your Cart"
        )

    def get_item_names(self) -> list[str]:
        """Zwraca listę nazw produktów znajdujących się w koszyku."""
        self._find_visible(self.CART_LIST)
        elements = self.driver.find_elements(*self.ITEM_NAME)
        return [el.text.strip() for el in elements]

    def remove_item_by_slug(self, slug: str) -> None:
        """Usuwa wskazany produkt z poziomu koszyka po slugu."""
        locator: Locator = (
            By.CSS_SELECTOR,
            f"[data-test='remove-{slug}'], [data-test^='remove'][id*='{slug}']",
        )
        self._click(locator)

    def continue_shopping(self) -> None:
        """Klika Continue Shopping i wraca do katalogu."""
        self._click(self.CONTINUE_SHOPPING_BUTTON)
        self.wait.until(lambda d: "/inventory.html" in d.current_url)

    def proceed_to_checkout(self) -> None:
        """Klika Checkout, przechodząc do kroku pierwszego formularza."""
        self._click(self.CHECKOUT_BUTTON)
        self.wait.until(lambda d: "/checkout-step-one.html" in d.current_url)