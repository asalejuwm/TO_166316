"""Testy katalogu produktów, sortowania i widoku szczegółów dla SauceDemo."""
import json
from pathlib import Path

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.product_detail_page import ProductDetailPage

ROOT_DIR = Path(__file__).resolve().parent.parent
USERS_PATH = ROOT_DIR / "data" / "users.json"
INVENTORY_PATH = ROOT_DIR / "data" / "inventory.json"


def _load_json(path: Path) -> dict:
    """Wczytuje plik JSON z danymi testowymi."""
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


VALID_USER = _load_json(USERS_PATH)["valid_user"]
INVENTORY_DATA = _load_json(INVENTORY_PATH)
SORT_CASES = [
    pytest.param(
        case["option"],
        case["field"],
        case["reverse"],
        id=case["id"],
    )
    for case in INVENTORY_DATA["sort_options"]
]


@pytest.fixture
def logged_in_inventory(driver) -> InventoryPage:
    """Loguje poprawnego użytkownika i zwraca obiekt strony katalogu."""
    login_page = LoginPage(driver)
    login_page.login_as(VALID_USER["username"], VALID_USER["password"])
    inventory_page = InventoryPage(driver)
    assert inventory_page.is_loaded()
    return inventory_page


@pytest.mark.parametrize("option,field,reverse", SORT_CASES)
def test_inv01_inv04_sortowanie_produktow(
    logged_in_inventory: InventoryPage,
    option: str,
    field: str,
    reverse: bool,
) -> None:
    """INV-01..INV-04: Sortowanie produktów po nazwie (A-Z/Z-A) oraz cenie."""
    logged_in_inventory.sort_by(option)

    if field == "name":
        actual = logged_in_inventory.get_all_product_names()
    else:
        actual = logged_in_inventory.get_all_product_prices()

    assert actual == sorted(actual, reverse=reverse)


def test_inv05_spojnosc_danych_produktu(
    driver, logged_in_inventory: InventoryPage
) -> None:
    """INV-05: Nazwa, opis i cena na liście zgadzają się z widokiem szczegółów."""
    product_name = INVENTORY_DATA["sample_product"]["name"]
    expected_details = logged_in_inventory.get_product_card_details(product_name)

    logged_in_inventory.open_product_details(product_name)
    detail_page = ProductDetailPage(driver)
    actual_details = detail_page.get_details()

    assert "/inventory-item.html" in detail_page.current_url()
    assert actual_details == expected_details


def test_inv06_powrot_z_detali_z_zachowaniem_koszyka(
    driver, logged_in_inventory: InventoryPage
) -> None:
    """INV-06: Dodanie produktu w detalach i powrót Back to products zachowuje koszyk."""
    product_name = INVENTORY_DATA["sample_product"]["name"]
    logged_in_inventory.open_product_details(product_name)

    detail_page = ProductDetailPage(driver)
    detail_page.add_to_cart()
    detail_page.go_back_to_products()

    assert logged_in_inventory.is_loaded()
    assert logged_in_inventory.get_cart_badge_count() == 1


def test_inv07_koszyk_z_katalogu_i_odswiezenie(
    logged_in_inventory: InventoryPage,
) -> None:
    """INV-07: Dodanie/usunięcie z katalogu (0 -> 1 -> 0) i trwałość po refresh."""
    slug = INVENTORY_DATA["sample_product"]["slug"]
    assert logged_in_inventory.get_cart_badge_count() == 0

    logged_in_inventory.add_product_by_slug(slug)
    assert logged_in_inventory.get_cart_badge_count() == 1

    logged_in_inventory.refresh_page()
    assert logged_in_inventory.get_cart_badge_count() == 1

    logged_in_inventory.remove_product_by_slug(slug)
    assert logged_in_inventory.get_cart_badge_count() == 0


@pytest.mark.xfail(
    reason="Defekt aplikacji SauceDemo: konto problem_user nie zmienia kolejności sortowania",
    strict=True,
)
def test_inv08_defekt_sortowania_problem_user(driver) -> None:
    """INV-08: Weryfikacja znanego defektu sortowania na koncie problem_user."""
    alt = INVENTORY_DATA["alternative_accounts"]
    login_page = LoginPage(driver)
    login_page.login_as(alt["problem_user"], alt["password"])

    inventory_page = InventoryPage(driver)
    assert inventory_page.is_loaded()

    inventory_page.sort_by("za")
    names = inventory_page.get_all_product_names()
    assert names == sorted(names, reverse=True)