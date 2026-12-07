"""Self-study tasks: waits, dynamic controls, alerts, iframes, custom wait class."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import INTERNET_URL
from helpers import open_page

PARAGRAPHS = (By.CLASS_NAME, "jscroll-added")
LOADING = (By.CLASS_NAME, "jscroll-loading")


class AtLeastParagraphs:
    """Custom expected condition: scrolls down until at least N paragraphs load."""

    def __init__(self, min_count: int):
        self.min_count = min_count

    def __call__(self, driver):
        if driver.find_elements(*LOADING):
            return False
        count = len(driver.find_elements(*PARAGRAPHS))
        if count >= self.min_count:
            return count
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        return False


def test_task1_dynamic_loading_invisibility_of_loader(driver):
    """Task 1: /dynamic_loading/1 — #loading becomes visible, then disappears."""
    open_page(driver, f"{INTERNET_URL}/dynamic_loading/1", By.CSS_SELECTOR, "#start button")
    driver.find_element(By.CSS_SELECTOR, "#start button").click()

    loader = driver.find_element(By.ID, "loading")
    wait = WebDriverWait(driver, timeout=10)
    wait.until(EC.visibility_of(loader))
    wait.until(EC.invisibility_of_element(loader))

    heading = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#finish h4")))
    assert heading.text == "Hello World!"


def test_task2_dynamic_controls_enable_input(driver):
    """Task 2: /dynamic_controls — click Enable, wait for clickable input, type text."""
    open_page(driver, f"{INTERNET_URL}/dynamic_controls", By.CSS_SELECTOR, "#input-example button")
    driver.find_element(By.CSS_SELECTOR, "#input-example button").click()

    input_box = WebDriverWait(driver, timeout=10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "#input-example input[type='text']"))
    )
    input_box.send_keys("Automated text")
    assert input_box.get_attribute("value") == "Automated text"


def test_task3_dismiss_prompt_alert(driver):
    """Task 3: /javascript_alerts — cancel prompt and check result text."""
    open_page(driver, f"{INTERNET_URL}/javascript_alerts", By.XPATH, "//button[text()='Click for JS Prompt']")
    driver.find_element(By.XPATH, "//button[text()='Click for JS Prompt']").click()

    alert = WebDriverWait(driver, timeout=5).until(EC.alert_is_present())
    alert.dismiss()

    result = driver.find_element(By.ID, "result").text
    assert result == "You entered: null"


def test_task4_iframe_tinymce_editor(driver):
    """Task 4: /iframe — switch to #mce_0_ifr and read #tinymce text."""
    open_page(driver, f"{INTERNET_URL}/iframe", By.ID, "mce_0_ifr")
    driver.switch_to.frame("mce_0_ifr")
    editor_text = driver.find_element(By.ID, "tinymce").text
    assert len(editor_text) > 0
    driver.switch_to.default_content()


def test_task5_infinite_scroll_condition_class(driver):
    """Task 5 (*): custom wait condition class scrolling until >= 5 paragraphs."""
    open_page(driver, f"{INTERNET_URL}/infinite_scroll", By.CLASS_NAME, "jscroll-added")
    count = WebDriverWait(driver, timeout=15).until(AtLeastParagraphs(5))
    assert count >= 5