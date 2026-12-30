"""Page Object dla katalogu produktów SauceDemo."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class InventoryPage(BasePage):
    """Reprezentuje widok katalogu produktów po zalogowaniu."""

    TITLE: Locator = (By.CSS_SELECTOR, "[data-test='title']")
    BURGER_MENU_BUTTON: Locator = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK: Locator = (By.ID, "logout_sidebar_link")
    INVENTORY_LIST: Locator = (By.CSS_SELECTOR, "[data-test='inventory-list']")
    INVENTORY_ITEM: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    ITEM_NAME: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_DESC: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item-desc']")
    ITEM_PRICE: Locator = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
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

    def get_all_product_names(self) -> list[str]:
        """Zwraca listę nazw wszystkich widocznych produktów w aktualnej kolejności."""
        self._find_visible(self.INVENTORY_LIST)
        elements = self.driver.find_elements(*self.ITEM_NAME)
        return [el.text.strip() for el in elements]

    def get_all_product_prices(self) -> list[float]:
        """Zwraca listę cen (float) wszystkich widocznych produktów."""
        self._find_visible(self.INVENTORY_LIST)
        elements = self.driver.find_elements(*self.ITEM_PRICE)
        return [float(el.text.strip().lstrip("$")) for el in elements]

    def get_product_card_details(self, product_name: str) -> dict[str, str]:
        """Zwraca nazwę, opis i cenę konkretnego produktu z listy."""
        self._find_visible(self.INVENTORY_LIST)
        cards = self.driver.find_elements(*self.INVENTORY_ITEM)
        for card in cards:
            name = card.find_element(*self.ITEM_NAME).text.strip()
            if name == product_name:
                desc = card.find_element(*self.ITEM_DESC).text.strip()
                price = card.find_element(*self.ITEM_PRICE).text.strip()
                return {"name": name, "desc": desc, "price": price}
        raise ValueError(f"Nie znaleziono produktu: {product_name}")

    def open_product_details(self, product_name: str) -> None:
        """Klika link nazwy wskazanego produktu i czeka na przejście do szczegółów."""
        self._find_visible(self.INVENTORY_LIST)
        cards = self.driver.find_elements(*self.INVENTORY_ITEM)
        for card in cards:
            name_el = card.find_element(*self.ITEM_NAME)
            if name_el.text.strip() == product_name:
                link = card.find_element(By.CSS_SELECTOR, "a[id$='_title_link'], a")
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center'});", link
                )
                self.wait.until(lambda d: link.is_displayed() and link.is_enabled())
                link.click()
                self.wait.until(lambda d: "/inventory-item.html" in d.current_url)
                return
        raise ValueError(f"Nie znaleziono produktu: {product_name}")

    def add_product_by_slug(self, slug: str) -> None:
        """Dodaje produkt do koszyka po jego slugu w atrybucie data-test."""
        locator: Locator = (
            By.CSS_SELECTOR,
            f"[data-test='add-to-cart-{slug}'], [data-test^='add-to-cart'][id*='{slug}']",
        )
        element = self._find_clickable(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        element.click()
        self.wait.until(lambda d: self.get_cart_badge_count() >= 1)

    def remove_product_by_slug(self, slug: str) -> None:
        """Usuwa produkt z koszyka z poziomu katalogu po jego slugu."""
        current = self.get_cart_badge_count()
        locator: Locator = (
            By.CSS_SELECTOR,
            f"[data-test='remove-{slug}'], [data-test^='remove'][id*='{slug}']",
        )
        element = self._find_clickable(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        element.click()
        self.wait.until(lambda d: self.get_cart_badge_count() < current)

    def get_cart_badge_count(self) -> int:
        """Zwraca liczbę z licznika koszyka lub 0, gdy badge nie jest widoczny."""
        elements = self.driver.find_elements(*self.CART_BADGE)
        if not elements or not elements[0].is_displayed():
            return 0
        return int(elements[0].text.strip())

    def open_cart(self) -> None:
        """Przechodzi do widoku koszyka."""
        self._click(self.CART_LINK)

    def refresh_page(self) -> None:
        """Odświeża bieżący widok katalogu."""
        self.driver.refresh()
        self.wait.until(lambda d: self.is_loaded())