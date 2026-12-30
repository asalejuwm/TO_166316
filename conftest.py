"""Konfiguracja pytest i WebDriver dla projektu SauceDemo."""
from datetime import datetime
from pathlib import Path
from typing import Generator

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

BASE_URL = "https://www.saucedemo.com/"
REPORTS_DIR = Path(__file__).parent / "reports"


@pytest.fixture
def driver() -> Generator[webdriver.Chrome, None, None]:
    """Tworzy instancję Chrome WebDriver i zamyka ją po teście."""
    options = Options()
    # Odkomentuj poniższą linię, jeśli chcesz uruchamiać testy bez okna przeglądarki:
    # options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,800")
    options.add_argument("--disable-features=PasswordLeakDetection")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
        },
    )

    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(0)
    browser.get(BASE_URL)
    try:
        yield browser
    finally:
        browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
    """Zapisuje zrzut ekranu w katalogu reports/ przy niepowodzeniu testu."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        web_driver = item.funcargs.get("driver")
        if web_driver is not None:
            REPORTS_DIR.mkdir(parents=True, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            safe_name = item.name.replace("/", "_").replace("\\", "_")
            screenshot_path = REPORTS_DIR / f"{safe_name}_{timestamp}.png"
            web_driver.save_screenshot(str(screenshot_path))