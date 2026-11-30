"""SklepTO contact form tests."""
from selenium.webdriver.common.by import By
from conftest import SKLEPTO_URL
from helpers import open_page, wait_for
import pytest


def open_contact_page(driver):
    """Opens the Contact page via menu and waits for the form."""
    open_page(driver, f"{SKLEPTO_URL}/index.php", By.ID, "nav-kontakt")
    driver.find_element(By.ID, "nav-kontakt").click()
    return wait_for(driver, By.ID, "wyslij")


def test_valid_contact_submission(driver, clean_db):
    """REQ-KON-05"""
    open_contact_page(driver)
    driver.find_element(By.ID, "imie").send_keys("Jan")
    driver.find_element(By.ID, "email").send_keys("jan@example.com")
    driver.find_element(By.ID, "wiadomosc").send_keys("Test message from Selenium.")
    driver.find_element(By.ID, "wyslij").click()

    success = wait_for(driver, By.ID, "sukces")
    assert "Dziękujemy za wiadomość." in success.text


def test_empty_contact_form_messages(driver):
    """REQ-KON-02, REQ-KON-03, REQ-KON-04"""
    open_contact_page(driver)
    driver.find_element(By.ID, "wyslij").click()

    body_text = driver.find_element(By.TAG_NAME, "body").text
    assert "Podaj imię." in body_text
    assert "Niepoprawny adres e-mail." in body_text
    assert "Wpisz treść wiadomości." in body_text

@pytest.mark.xfail(reason="DEF-01", strict=True)
def test_contact_ui_checklist(driver):
    """REQ-UI-03, REQ-UI-04, REQ-UI-05"""
    open_contact_page(driver)
    form = driver.find_element(By.TAG_NAME, "form")

    images = driver.find_elements(By.TAG_NAME, "img")
    for img in images:
        alt = (img.get_attribute("alt") or "").strip()
        assert alt != "", "Image missing non-empty alt attribute"

    email_input = form.find_element(By.CSS_SELECTOR, "input[type='email']")
    assert email_input.get_attribute("type") == "email"

    visible_inputs = [
        el
        for el in form.find_elements(By.CSS_SELECTOR, "input, textarea, select")
        if el.is_displayed() and el.get_attribute("type") not in ("submit", "button", "hidden")
    ]
    labels = form.find_elements(By.TAG_NAME, "label")
    label_fors = {lbl.get_attribute("for") for lbl in labels if lbl.get_attribute("for")}

    for field in visible_inputs:
        field_id = field.get_attribute("id")
        assert field_id and field_id in label_fors, f"Missing label[for='{field_id}']"