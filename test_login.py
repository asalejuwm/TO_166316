"""SklepTO login and account locking tests."""
import pytest
from selenium.webdriver.common.by import By
from conftest import SKLEPTO_URL
from helpers import open_page, wait_for


def log_in(driver, login, password):
    """Fills in the login form; returns the #flash message."""
    open_page(driver, f"{SKLEPTO_URL}/logowanie.php", By.ID, "form-logowanie")
    driver.find_element(By.ID, "login").send_keys(login)
    driver.find_element(By.ID, "haslo").send_keys(password)
    driver.find_element(By.ID, "zaloguj").click()
    return wait_for(driver, By.ID, "flash")


def test_valid_login(driver):
    """REQ-LOG-02"""
    flash = log_in(driver, "jan", "Haslo123")
    assert flash.text == "Zalogowano jako jan."
    assert driver.current_url.endswith("/index.php")
    assert "Zalogowano: jan" in driver.page_source


@pytest.mark.parametrize(
    "login, password, expected_message",
    [
        ("jan", "WrongPass1", "Błędny login lub hasło. Pozostało prób: 2."),
        ("nonexistent_user", "Haslo123", "Błędny login lub hasło."),
        ("zablokowany", "Haslo123", "Konto jest zablokowane. Skontaktuj się z administratorem."),
        ("", "", "Błędny login lub hasło."),
    ],
    ids=["wrong-password", "unknown-login", "locked-account", "empty-fields"],
)
def test_invalid_login_ep(driver, login, password, expected_message):
    """REQ-LOG-03, REQ-LOG-05, REQ-LOG-06"""
    flash = log_in(driver, login, password)
    assert expected_message in flash.text
    assert driver.current_url.endswith("/logowanie.php")


def test_logout(driver):
    """REQ-LOG-07"""
    log_in(driver, "jan", "Haslo123")
    driver.find_element(By.PARTIAL_LINK_TEXT, "Wyloguj").click()
    flash = wait_for(driver, By.ID, "flash")
    assert flash.text == "Wylogowano."


def test_three_failed_attempts_lock_account(driver, clean_db):
    """REQ-LOG-04, REQ-LOG-08"""
    for _ in range(3):
        log_in(driver, "anna", "WrongPass1")

    driver.find_element(By.LINK_TEXT, "Administracja").click()
    wait_for(driver, By.TAG_NAME, "table")
    assert "LOCKED" in driver.page_source