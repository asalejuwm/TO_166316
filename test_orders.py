"""SklepTO orders module tests."""
import pytest
from selenium.webdriver.common.by import By
from conftest import SKLEPTO_URL
from helpers import open_page, wait_for


def log_in_as_jan(driver):
    """Logs in as default active user 'jan' and returns the #flash element."""
    open_page(driver, f"{SKLEPTO_URL}/logowanie.php", By.ID, "login")
    driver.find_element(By.ID, "login").send_keys("jan")
    driver.find_element(By.ID, "haslo").send_keys("Haslo123")
    driver.find_element(By.ID, "zaloguj").click()
    return wait_for(driver, By.ID, "flash")


def open_orders_page(driver):
    """Navigates to orders page and waits for the new-order input."""
    return open_page(driver, f"{SKLEPTO_URL}/zamowienia.php", By.ID, "kwota")


def test_unauthenticated_redirect_to_login(driver):
    """REQ-ZAM-01"""
    driver.get(f"{SKLEPTO_URL}/zamowienia.php")
    flash = wait_for(driver, By.ID, "flash")
    assert "Zaloguj się, aby zobaczyć zamówienia." in flash.text
    assert driver.current_url.endswith("/logowanie.php")


def test_jan_initial_orders_list(driver):
    """REQ-ZAM-02"""
    log_in_as_jan(driver)
    open_orders_page(driver)

    rows = driver.find_elements(By.CSS_SELECTOR, "table tr[id^='zam-']")
    assert len(rows) == 5

    expected_statuses = {
        "zam-1": "Nowe",
        "zam-2": "Opłacone",
        "zam-3": "Wysłane",
        "zam-4": "Dostarczone",
        "zam-5": "Anulowane",
    }
    for row_id, expected_status in expected_statuses.items():
        row = driver.find_element(By.ID, row_id)
        assert expected_status in row.text


def test_create_new_order(driver, clean_db):
    """REQ-ZAM-03"""
    log_in_as_jan(driver)
    open_orders_page(driver)

    amount_input = driver.find_element(By.ID, "kwota")
    amount_input.clear()
    amount_input.send_keys("149.99")
    driver.find_element(By.ID, "nowe-zamowienie").click()

    flash = wait_for(driver, By.ID, "flash")
    assert "Utworzono zamówienie #" in flash.text
    assert "Nowe" in driver.find_element(By.TAG_NAME, "body").text


@pytest.mark.parametrize(
    "bad_amount",
    ["0", "-10", "abc"],
    ids=["zero", "negative", "non-numeric"],
)
def test_create_order_invalid_amount(driver, clean_db, bad_amount):
    """REQ-ZAM-03"""
    log_in_as_jan(driver)
    open_orders_page(driver)

    amount_input = driver.find_element(By.ID, "kwota")
    amount_input.clear()
    amount_input.send_keys(bad_amount)
    driver.find_element(By.ID, "nowe-zamowienie").click()

    wait_for(driver, By.ID, "kwota")
    body_text = driver.execute_script("return document.body.innerText;")
    assert "Kwota zamówienia musi być dodatnią liczbą." in body_text


def test_pay_new_order_transition(driver, clean_db):
    """REQ-ZAM-04, REQ-ZAM-06"""
    log_in_as_jan(driver)
    open_orders_page(driver)

    order_row = driver.find_element(By.ID, "zam-1")
    order_row.find_element(By.CSS_SELECTOR, "button[class*='akcja']").click()

    flash = wait_for(driver, By.ID, "flash")
    assert "Zamówienie #1: Nowe → Opłacone." in flash.text
    assert "Opłacone" in driver.find_element(By.ID, "zam-1").text


@pytest.mark.xfail(reason="DEF-03", strict=True)
def test_action_buttons_match_order_status(driver):
    """REQ-ZAM-05"""
    log_in_as_jan(driver)
    open_orders_page(driver)

    # Final statuses (#4 Dostarczone, #5 Anulowane) should have no action buttons
    for final_id in ("zam-4", "zam-5"):
        buttons = driver.find_elements(By.CSS_SELECTOR, f"#{final_id} button")
        assert buttons == []

    # Order #1 (Nowe) should allow paying or cancelling
    order1_buttons_text = " ".join(
        btn.text for btn in driver.find_elements(By.CSS_SELECTOR, "#zam-1 button")
    )
    assert "Opłać" in order1_buttons_text
    assert "Anuluj" in order1_buttons_text


def test_forbidden_transition_via_direct_url(driver, clean_db):
    """REQ-ZAM-07"""
    log_in_as_jan(driver)
    driver.get(f"{SKLEPTO_URL}/akcja.php?id=4&akcja=anuluj")

    flash = wait_for(driver, By.ID, "flash")
    assert "Niedozwolone przejście: Dostarczone → anuluj." in flash.text
    open_orders_page(driver)
    assert "Dostarczone" in driver.find_element(By.ID, "zam-4").text


def test_other_users_order_action_rejected(driver, clean_db):
    """REQ-ZAM-08"""
    log_in_as_jan(driver)
    # Order #6 belongs to 'anna' in initial data
    driver.get(f"{SKLEPTO_URL}/akcja.php?id=6&akcja=oplac")

    flash = wait_for(driver, By.ID, "flash")
    assert "Nie znaleziono zamówienia." in flash.text