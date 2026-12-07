"""DevTools exercise: CSS and XPath locators.

Fill in the table: for each element enter a CSS selector
and an XPath expression (checked in DevTools: $$() and $x()).
"""
import pytest
from selenium.webdriver.common.by import By
from config import INTERNET_URL, SELENIUM_WEB_URL
from helpers import open_page

I, W = INTERNET_URL, SELENIUM_WEB_URL + "/web-form.html"
LOCATORS = [
    (I + "/login", "#username", "//input[@id='username']"),  # 1 Username field
    (I + "/login", "button[type='submit']", "//button[@type='submit']"),  # 2 Login button
    (I + "/login", "label[for='password']", "//label[@for='password']"),  # 3 Password label
    (
        I + "/checkboxes",
        "#checkboxes input[type='checkbox']:nth-of-type(2)",
        "(//form[@id='checkboxes']//input[@type='checkbox'])[2]",
    ),  # 4 second checkbox
    (
        I + "/tables",
        "#table2 tbody tr:nth-of-type(3) td.email",
        "//table[@id='table2']/tbody/tr[3]/td[@class='email']",
    ),  # 5 J. Doe's e-mail (table 2)
    (
        I + "/tables",
        "#table1 thead th:nth-of-type(4)",
        "//table[@id='table1']//th[span[text()='Due']]",
    ),  # 6 Due header (table 1)
    (
        I + "/add_remove_elements/",
        "button[onclick='addElement()']",
        "//button[@onclick='addElement()']",
    ),  # 7 Add Element
    (W, "#my-text-id", "//input[@id='my-text-id']"),  # 8 Text input field
    (W, "input[name='my-disabled']", "//input[@name='my-disabled']"),  # 9 Disabled input field
    (
        W,
        "select[name='my-select'] option[value='2']",
        "//select[@name='my-select']/option[@value='2']",
    ),  # 10 option "Two"
    (W, "form button[type='submit']", "//form//button[@type='submit']"),  # 11 Submit button
    (W, "a[href*='index']", "//a[contains(@href, 'index')]"),  # 12 Return to index link
]


@pytest.mark.parametrize("url, css, xpath", LOCATORS)
def test_css_and_xpath(driver, url, css, xpath):
    if not css or not xpath:
        pytest.skip("TODO: fill in the locators")
    open_page(driver, url, By.CSS_SELECTOR, "#content, form")
    by_css = driver.find_elements(By.CSS_SELECTOR, css)
    by_xpath = driver.find_elements(By.XPATH, xpath)
    assert len(by_css) == 1, "CSS: expected exactly 1 element"
    assert len(by_xpath) == 1, "XPath: expected exactly 1 element"
    assert by_css[0] == by_xpath[0]           # the same element