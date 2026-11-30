"""SklepTO pages and navigation menu tests."""
import pytest
from selenium.webdriver.common.by import By
from conftest import SKLEPTO_URL
from helpers import open_page, wait_for


UNAUTH_MENU_ITEMS = [
    ("nav-home", "Start"),
    ("nav-rejestracja", "Rejestracja"),
    ("nav-kalkulator", "Kalkulator"),
    ("nav-zamowienia", "Zamówienia"),
    ("nav-kontakt", "Kontakt"),
    ("nav-admin", "Administracja"),
    ("nav-logowanie", "Logowanie"),
]


@pytest.mark.parametrize(
    "path, expected_title",
    [
        ("index.php", "SklepTO – strona główna"),
        ("rejestracja.php", "SklepTO – rejestracja"),
        ("logowanie.php", "SklepTO – logowanie"),
        ("kalkulator.php", "SklepTO – kalkulator zamówienia"),
        pytest.param(
            "kontakt.php",
            "SklepTO – kontakt",
            marks=pytest.mark.xfail(reason="DEF-04", strict=True),
        ),
        ("admin.php", "SklepTO – administracja"),
    ],
    ids=["home", "register", "login", "calculator", "contact", "admin"],
)
def test_page_titles_and_footer_version(driver, path, expected_title):
    """REQ-UI-02, REQ-UI-07"""
    open_page(driver, f"{SKLEPTO_URL}/{path}", By.CSS_SELECTOR, "nav#menu")
    assert driver.title.strip().lower() == expected_title.lower()
    footer_text = driver.find_element(By.TAG_NAME, "footer").text
    assert "Wersja" in footer_text


def test_unauthenticated_menu_items(driver):
    """REQ-UI-01"""
    open_page(driver, f"{SKLEPTO_URL}/index.php", By.CSS_SELECTOR, "nav#menu")
    menu = driver.find_element(By.CSS_SELECTOR, "nav#menu")
    links = menu.find_elements(By.TAG_NAME, "a")
    link_texts = [link.text.strip() for link in links if link.is_displayed()]

    for _, label in UNAUTH_MENU_ITEMS:
        assert label in link_texts

    for element_id, label in UNAUTH_MENU_ITEMS:
        el = menu.find_element(By.ID, element_id)
        assert el.is_displayed()
        assert el.text.strip() == label


@pytest.mark.parametrize(
    "nav_id, expected_path",
    [
        ("nav-rejestracja", "rejestracja.php"),
        ("nav-kalkulator", "kalkulator.php"),
        ("nav-kontakt", "kontakt.php"),
        ("nav-admin", "admin.php"),
        ("nav-logowanie", "logowanie.php"),
        ("nav-home", "index.php"),
    ],
    ids=["to-register", "to-calculator", "to-contact", "to-admin", "to-login", "to-home"],
)
def test_menu_navigation_opens_target_page(driver, nav_id, expected_path):
    """REQ-UI-01"""
    open_page(driver, f"{SKLEPTO_URL}/index.php", By.CSS_SELECTOR, f"#{nav_id}")
    driver.find_element(By.ID, nav_id).click()
    wait_for(driver, By.CSS_SELECTOR, "nav#menu")
    assert driver.current_url.endswith(f"/{expected_path}")