"""Testy funkcjonalności logowania i sesji dla SauceDemo."""
import json
from pathlib import Path

import pytest

from conftest import BASE_URL
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "users.json"


def _load_users_data() -> dict:
    """Wczytuje dane testowe użytkowników z pliku JSON."""
    with open(DATA_PATH, encoding="utf-8") as handle:
        return json.load(handle)


USERS_DATA = _load_users_data()
VALID_USER = USERS_DATA["valid_user"]
NEGATIVE_CASES = [
    pytest.param(
        case["username"],
        case["password"],
        case["expected_error"],
        id=case["id"],
    )
    for case in USERS_DATA["negative_cases"]
]
PROTECTED_ROUTES = [
    pytest.param(route, id=route.strip("/").replace(".", "-"))
    for route in USERS_DATA["protected_routes"]
]


def test_log01_poprawne_logowanie(driver) -> None:
    """LOG-01: Poprawne logowanie kontem standard_user."""
    login_page = LoginPage(driver)
    login_page.login_as(VALID_USER["username"], VALID_USER["password"])

    inventory_page = InventoryPage(driver)
    assert inventory_page.is_loaded()
    assert "/inventory.html" in inventory_page.current_url()


@pytest.mark.parametrize("username,password,expected_error", NEGATIVE_CASES)
def test_log02_log05_log08_logowanie_niepoprawne(
    driver, username: str, password: str, expected_error: str
) -> None:
    """LOG-02..LOG-05, LOG-08: Scenariusze negatywne, puste pola i białe znaki."""
    login_page = LoginPage(driver)
    login_page.login_as(username, password)

    assert expected_error in login_page.get_error_message()
    assert login_page.is_login_button_visible()


def test_log06_wylogowanie(driver) -> None:
    """LOG-06: Wylogowanie użytkownika z poziomu menu bocznego."""
    login_page = LoginPage(driver)
    login_page.login_as(VALID_USER["username"], VALID_USER["password"])

    inventory_page = InventoryPage(driver)
    assert inventory_page.is_loaded()

    inventory_page.logout()
    assert login_page.is_login_button_visible()
    assert login_page.current_url().rstrip("/") == BASE_URL.rstrip("/")


@pytest.mark.parametrize("route", PROTECTED_ROUTES)
def test_log07_blokada_dostepu_bez_sesji(driver, route: str) -> None:
    """LOG-07: Bezpośrednie wejście na chroniony URL bez sesji blokuje dostęp."""
    driver.get(f"{BASE_URL.rstrip('/')}{route}")

    login_page = LoginPage(driver)
    assert login_page.is_login_button_visible()
    assert "You can only access" in login_page.get_error_message()