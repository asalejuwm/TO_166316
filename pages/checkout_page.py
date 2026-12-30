"""Page Object dla procesu zamówienia (Checkout Step One, Two, Complete) w SauceDemo."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class CheckoutPage(BasePage):
    """Obsługuje formularz danych nabywcy, podsumowanie oraz potwierdzenie zakupu."""

    TITLE: Locator = (By.CSS_SELECTOR, "[data-test='title']")
    FIRST_NAME_INPUT: Locator = (By.CSS_SELECTOR, "[data-test='firstName']")
    LAST_NAME_INPUT: Locator = (By.CSS_SELECTOR, "[data-test='lastName']")
    POSTAL_CODE_INPUT: Locator = (By.CSS_SELECTOR, "[data-test='postalCode']")
    CONTINUE_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='continue']")
    CANCEL_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='cancel']")
    ERROR_MESSAGE: Locator = (By.CSS_SELECTOR, "[data-test='error']")

    SUBTOTAL_LABEL: Locator = (By.CSS_SELECTOR, "[data-test='subtotal-label']")
    TAX_LABEL: Locator = (By.CSS_SELECTOR, "[data-test='tax-label']")
    TOTAL_LABEL: Locator = (By.CSS_SELECTOR, "[data-test='total-label']")
    FINISH_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='finish']")

    COMPLETE_HEADER: Locator = (By.CSS_SELECTOR, "[data-test='complete-header']")
    BACK_HOME_BUTTON: Locator = (By.CSS_SELECTOR, "[data-test='back-to-products']")

    def fill_customer_info(
        self, first_name: str, last_name: str, postal_code: str
    ) -> None:
        """Wypełnia pola danych nabywcy w kroku pierwszym checkoutu."""
        self._type(self.FIRST_NAME_INPUT, first_name)
        self._type(self.LAST_NAME_INPUT, last_name)
        self._type(self.POSTAL_CODE_INPUT, postal_code)

    def submit_step_one(self) -> None:
        """Klika Continue na formularzu danych nabywcy."""
        self._click(self.CONTINUE_BUTTON)

    def cancel(self) -> None:
        """Klika przycisk Cancel na aktualnym etapie checkoutu."""
        self._click(self.CANCEL_BUTTON)

    def get_error_message(self) -> str:
        """Zwraca komunikat błędu walidacji z kroku pierwszego."""
        return self._get_text(self.ERROR_MESSAGE)

    def is_step_two_loaded(self) -> bool:
        """Sprawdza, czy załadowano podsumowanie zamówienia (/checkout-step-two.html)."""
        return (
            "/checkout-step-two.html" in self.current_url()
            and self._get_text(self.TITLE) == "Checkout: Overview"
        )

    @staticmethod
    def _parse_amount(label_text: str) -> float:
        """Wyciąga wartość liczbową (float) z etykiety z symbolem dolara."""
        _, amount_str = label_text.split("$", maxsplit=1)
        return float(amount_str.strip())

    def get_summary_amounts(self) -> tuple[float, float, float]:
        """Zwraca krotkę (item_total, tax, total) z podsumowania zamówienia."""
        item_total = self._parse_amount(self._get_text(self.SUBTOTAL_LABEL))
        tax = self._parse_amount(self._get_text(self.TAX_LABEL))
        total = self._parse_amount(self._get_text(self.TOTAL_LABEL))
        return item_total, tax, total

    def finish_checkout(self) -> None:
        """Finalizuje zamówienie przyciskiem Finish."""
        self._click(self.FINISH_BUTTON)
        self.wait.until(lambda d: "/checkout-complete.html" in d.current_url)

    def get_complete_header(self) -> str:
        """Zwraca nagłówek potwierdzenia złożenia zamówienia."""
        return self._get_text(self.COMPLETE_HEADER)