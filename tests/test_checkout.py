"""Testy koszyka i procesu zamówienia (Checkout) dla SauceDemo."""
import json
from pathlib import Path

import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

ROOT_DIR = Path(__file__).resolve().parent.parent
USERS_PATH = ROOT_DIR / "data" / "users.json"
CHECKOUT_PATH = ROOT_DIR / "data" / "checkout.json"


def _load_json(path: Path) -> dict:
    """Wczytuje dane testowe z pliku JSON."""
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


VALID_USER = _load_json(USERS_PATH)["valid_user"]
CHECKOUT_DATA = _load_json(CHECKOUT_PATH)
PRODUCTS = CHECKOUT_DATA["products"]
VALID_CUSTOMER = CHECKOUT_DATA["valid_customer"]

MISSING_FIELD_CASES = [
    pytest.param(
        case["first_name"],
        case["last_name"],
        case["postal_code"],
        case["expected_error"],
        id=case["id"],
    )
    for case in CHECKOUT_DATA["missing_fields_cases"]
]

BOUNDARY_CUSTOMER_CASES = [
    pytest.param(
        case["first_name"],
        case["last_name"],
        case["postal_code"],
        id=case["id"],
    )
    for case in CHECKOUT_DATA["boundary_customer_cases"]
]


@pytest.fixture
def logged_in_inventory(driver) -> InventoryPage:
    """Loguje poprawnego użytkownika i zwraca stronę katalogu."""
    login_page = LoginPage(driver)
    login_page.login_as(VALID_USER["username"], VALID_USER["password"])
    inventory_page = InventoryPage(driver)
    assert inventory_page.is_loaded()
    return inventory_page


def test_chk01_dodanie_wielu_pozycji_do_koszyka(
    driver, logged_in_inventory: InventoryPage
) -> None:
    """CHK-01: Dodanie wielu produktów aktualizuje badge i listę w koszyku."""
    for product in PRODUCTS:
        logged_in_inventory.add_product_by_slug(product["slug"])

    assert logged_in_inventory.get_cart_badge_count() == len(PRODUCTS)
    logged_in_inventory.open_cart()

    cart_page = CartPage(driver)
    assert cart_page.is_loaded()
    assert cart_page.get_item_names() == [p["name"] for p in PRODUCTS]


def test_chk02_usuniecie_pozycji_z_koszyka(
    driver, logged_in_inventory: InventoryPage
) -> None:
    """CHK-02: Usunięcie jednego produktu w koszyku aktualizuje listę i licznik."""
    for product in PRODUCTS:
        logged_in_inventory.add_product_by_slug(product["slug"])

    logged_in_inventory.open_cart()
    cart_page = CartPage(driver)
    assert cart_page.is_loaded()

    cart_page.remove_item_by_slug(PRODUCTS[0]["slug"])
    assert cart_page.get_item_names() == [PRODUCTS[1]["name"]]
    assert logged_in_inventory.get_cart_badge_count() == 1


def test_chk03_continue_shopping_zachowuje_koszyk(
    driver, logged_in_inventory: InventoryPage
) -> None:
    """CHK-03: Continue Shopping wraca do katalogu bez utraty zawartości koszyka."""
    logged_in_inventory.add_product_by_slug(PRODUCTS[0]["slug"])
    logged_in_inventory.open_cart()

    cart_page = CartPage(driver)
    assert cart_page.is_loaded()
    cart_page.continue_shopping()

    assert logged_in_inventory.is_loaded()
    assert logged_in_inventory.get_cart_badge_count() == 1


def test_chk04_pusty_koszyk_przejscie_do_checkoutu(
    driver, logged_in_inventory: InventoryPage
) -> None:
    """CHK-04: Sprawdzenie zachowania aplikacji przy próbie checkoutu z pustym koszykiem."""
    assert logged_in_inventory.get_cart_badge_count() == 0
    logged_in_inventory.open_cart()

    cart_page = CartPage(driver)
    assert cart_page.is_loaded()
    assert cart_page.get_item_names() == []

    # SauceDemo w aktualnej wersji przepuszcza pusty koszyk na /checkout-step-one.html
    cart_page.proceed_to_checkout()
    assert "/checkout-step-one.html" in driver.current_url


@pytest.mark.parametrize(
    "first_name,last_name,postal_code,expected_error", MISSING_FIELD_CASES
)
def test_chk05_chk07_walidacja_pustych_pol_nabywcy(
    driver,
    logged_in_inventory: InventoryPage,
    first_name: str,
    last_name: str,
    postal_code: str,
    expected_error: str,
) -> None:
    """CHK-05..CHK-07: Walidacja pustych pól First Name, Last Name i Postal Code."""
    logged_in_inventory.add_product_by_slug(PRODUCTS[0]["slug"])
    logged_in_inventory.open_cart()

    cart_page = CartPage(driver)
    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_customer_info(first_name, last_name, postal_code)
    checkout_page.submit_step_one()

    assert expected_error in checkout_page.get_error_message()
    assert "/checkout-step-one.html" in checkout_page.current_url()


@pytest.mark.parametrize("first_name,last_name,postal_code", BOUNDARY_CUSTOMER_CASES)
def test_chk08_graniczne_dlugosci_danych_nabywcy(
    driver,
    logged_in_inventory: InventoryPage,
    first_name: str,
    last_name: str,
    postal_code: str,
) -> None:
    """CHK-08 (EP/AWB): Graniczne długości i znaki w formularzu nabywcy."""
    logged_in_inventory.add_product_by_slug(PRODUCTS[0]["slug"])
    logged_in_inventory.open_cart()

    cart_page = CartPage(driver)
    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_customer_info(first_name, last_name, postal_code)
    checkout_page.submit_step_one()

    assert checkout_page.is_step_two_loaded()


def test_chk09_poprawnosc_wyliczen_sumy_i_podatku(
    driver, logged_in_inventory: InventoryPage
) -> None:
    """CHK-09: Weryfikacja matematyczna Item total + Tax == Total w podsumowaniu."""
    for product in PRODUCTS:
        logged_in_inventory.add_product_by_slug(product["slug"])

    logged_in_inventory.open_cart()
    CartPage(driver).proceed_to_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_customer_info(
        VALID_CUSTOMER["first_name"],
        VALID_CUSTOMER["last_name"],
        VALID_CUSTOMER["postal_code"],
    )
    checkout_page.submit_step_one()
    assert checkout_page.is_step_two_loaded()

    item_total, tax, total = checkout_page.get_summary_amounts()
    assert item_total > 0
    assert tax > 0
    assert round(item_total + tax, 2) == pytest.approx(total, abs=0.01)


def test_chk10_finalizacja_zamowienia_e2e(
    driver, logged_in_inventory: InventoryPage
) -> None:
    """CHK-10: Pełne przejście zakupowe E2E (Finish) i wyczyszczenie licznika koszyka."""
    logged_in_inventory.add_product_by_slug(PRODUCTS[0]["slug"])
    logged_in_inventory.open_cart()
    CartPage(driver).proceed_to_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_customer_info(
        VALID_CUSTOMER["first_name"],
        VALID_CUSTOMER["last_name"],
        VALID_CUSTOMER["postal_code"],
    )
    checkout_page.submit_step_one()
    assert checkout_page.is_step_two_loaded()

    checkout_page.finish_checkout()
    assert "Thank you for your order!" in checkout_page.get_complete_header()
    assert logged_in_inventory.get_cart_badge_count() == 0


def test_chk11_anulowanie_checkoutu_zachowuje_koszyk(
    driver, logged_in_inventory: InventoryPage
) -> None:
    """CHK-11: Cancel na kroku 1 i kroku 2 checkoutu nie usuwa produktów z koszyka."""
    logged_in_inventory.add_product_by_slug(PRODUCTS[0]["slug"])
    logged_in_inventory.open_cart()
    CartPage(driver).proceed_to_checkout()

    checkout_page = CheckoutPage(driver)
    # Anulowanie na kroku 1 -> powrót do koszyka
    checkout_page.cancel()
    cart_page = CartPage(driver)
    assert cart_page.is_loaded()
    assert logged_in_inventory.get_cart_badge_count() == 1

    # Przejście do kroku 2 i anulowanie -> powrót do katalogu z zachowanym koszykiem
    cart_page.proceed_to_checkout()
    checkout_page.fill_customer_info(
        VALID_CUSTOMER["first_name"],
        VALID_CUSTOMER["last_name"],
        VALID_CUSTOMER["postal_code"],
    )
    checkout_page.submit_step_one()
    assert checkout_page.is_step_two_loaded()

    checkout_page.cancel()
    assert logged_in_inventory.is_loaded()
    assert logged_in_inventory.get_cart_badge_count() == 1