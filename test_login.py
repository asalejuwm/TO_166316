"""Login on the-internet – equivalence partitioning (EP)."""
import pytest
from selenium.webdriver.common.by import By
from config import INTERNET_URL
from helpers import open_page, wait_for

USERNAME, PASSWORD = "tomsmith", "SuperSecretPassword!"


def log_in(driver, username, password):
    """Fills in the form; returns the #flash message."""
    open_page(driver, f"{INTERNET_URL}/login", By.ID, "login")
    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.CSS_SELECTOR, "#login button").click()
    return wait_for(driver, By.ID, "flash")


@pytest.mark.parametrize(
    "username, password, message, path",
    [
        (USERNAME, PASSWORD, "You logged into a secure area!", "/secure"),
        ("tomek", PASSWORD, "Your username is invalid!", "/login"),
        (USERNAME, "wrongpassword", "Your password is invalid!", "/login"),
        ("", "", "Your username is invalid!", "/login"),
    ],
    ids=["valid", "wrong-username", "wrong-password", "empty-fields"],
)
def test_login_ep(driver, username, password, message, path):
    flash = log_in(driver, username, password)
    assert message in flash.text
    assert driver.current_url.endswith(path)


def test_message_css_class(driver):
    flash = log_in(driver, USERNAME, "wrongpassword")
    assert "error" in flash.get_attribute("class").split()


### Zadanie samodzielne 1 ###

def test_wrong_username_and_password(driver):
    flash = log_in(driver, "tomek", "wrongpassword")
    assert "Your username is invalid!" in flash.text
    assert driver.current_url.endswith("/login")
    assert "error" in flash.get_attribute("class").split()

### Zadanie samodzielne 2 ###

def test_check_only_unchecked(driver):
    open_page(driver, f"{INTERNET_URL}/checkboxes", By.ID, "checkboxes")
    boxes = driver.find_elements(By.CSS_SELECTOR, "#checkboxes input[type='checkbox']")

    for box in boxes:
        if not box.is_selected():
            box.click()

    assert all(box.is_selected() for box in boxes)