"""SklepTO order calculator tests."""
import pytest
from selenium.webdriver.common.by import By
from conftest import SKLEPTO_URL
from helpers import open_page, wait_for
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def calculate_order(driver, amount, has_card=False, promo_code="", delivery_id="dostawa-kurier"):
    """Fills in the calculator form and clicks Calculate."""
    open_page(driver, f"{SKLEPTO_URL}/kalkulator.php", By.ID, "wartosc")

    amount_input = driver.find_element(By.ID, "wartosc")
    amount_input.clear()
    amount_input.send_keys(str(amount))

    card_checkbox = driver.find_element(By.ID, "karta")
    if card_checkbox.is_selected() != has_card:
        card_checkbox.click()

    code_input = driver.find_element(By.ID, "kod")
    code_input.clear()
    if promo_code:
        code_input.send_keys(promo_code)

    if delivery_id:
        driver.find_element(By.ID, delivery_id).click()

    driver.find_element(By.ID, "oblicz").click()
    return wait_for(driver, By.ID, "do-zaplaty")


@pytest.mark.xfail(reason="DEF-02", strict=True)
def test_calculator_spec_example(driver):
    """REQ-KAL-03, REQ-KAL-04, REQ-KAL-05, REQ-KAL-08"""
    calculate_order(
        driver,
        amount="150,00",
        has_card=True,
        promo_code=" student10 ",
        delivery_id="dostawa-kurier",
    )
    assert "15%" in driver.find_element(By.ID, "rabat").text
    assert "0.00 zł" in driver.find_element(By.ID, "koszt-dostawy").text
    assert "127.50 zł" in driver.find_element(By.ID, "do-zaplaty").text


@pytest.mark.parametrize(
    "amount, has_card, promo_code, delivery_id, exp_discount, exp_delivery, exp_total",
    [
        ("100.00", False, "", "dostawa-kurier", "0%", "15.00 zł", "115.00 zł"),
        ("100.00", True, "", "dostawa-kurier", "10%", "0.00 zł", "90.00 zł"),
        ("100.00", False, "STUDENT10", "dostawa-paczkomat", "10%", "10.00 zł", "100.00 zł"),
        ("200.00", False, "", "dostawa-kurier", "0%", "0.00 zł", "200.00 zł"),
    ],
    ids=["no-card-no-code", "card-only", "code-only-paczkomat", "free-shipping-200"],
)
def test_calculator_discounts_and_shipping(
    driver, amount, has_card, promo_code, delivery_id, exp_discount, exp_delivery, exp_total
):
    """REQ-KAL-03, REQ-KAL-05, REQ-KAL-06, REQ-KAL-07, REQ-KAL-08"""
    calculate_order(driver, amount, has_card, promo_code, delivery_id)
    assert exp_discount in driver.find_element(By.ID, "rabat").text
    assert exp_delivery in driver.find_element(By.ID, "koszt-dostawy").text
    assert exp_total in driver.find_element(By.ID, "do-zaplaty").text


@pytest.mark.parametrize(
    "bad_amount",
    ["0", "10000.01", "abc"],
    ids=["zero", "above-max", "non-numeric"],
)
def test_calculator_invalid_amount(driver, bad_amount):
    """REQ-KAL-02"""
    open_page(driver, f"{SKLEPTO_URL}/kalkulator.php", By.ID, "wartosc")
    amount_input = driver.find_element(By.ID, "wartosc")
    amount_input.clear()
    amount_input.send_keys(bad_amount)
    driver.find_element(By.ID, "oblicz").click()

    WebDriverWait(driver, 5).until(
        lambda d: bool(d.execute_script("return document.body && document.body.innerText.trim().length > 0;"))
    )
    body_text = driver.execute_script("return document.body.innerText;")
    assert "Wartość zamówienia musi być liczbą z zakresu 0,01–10000,00." in body_text