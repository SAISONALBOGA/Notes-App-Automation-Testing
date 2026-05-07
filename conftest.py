import os
import pytest
from datetime import datetime

from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

load_dotenv()

# Creates required folders before test execution.
# If a file exists with the same name, it is removed to avoid folder creation errors.

def ensure_folder(folder_name):
    if os.path.isfile(folder_name):
        os.remove(folder_name)
    os.makedirs(folder_name, exist_ok=True)


@pytest.fixture
def driver():
    ensure_folder("screenshots")
    ensure_folder("reports")

# Common Chrome options used for both local and Docker Grid execution.

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    headless = os.getenv("HEADLESS", "false").lower()

    if headless == "true":
        options.add_argument("--headless=new")

# If SELENIUM_GRID_URL is set, tests run on Docker Selenium Grid.
# If it is empty, tests run on local Chrome.

    grid_url = os.getenv("SELENIUM_GRID_URL")

    if grid_url:
        driver = webdriver.Remote(
            command_executor=grid_url,
            options=options
        )
    else:
        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )

    yield driver

    driver.quit()

# This hook captures a screenshot automatically whenever a UI test fails.
# It helps in debugging failed test cases from reports.

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver", None)

        if driver:
            ensure_folder("screenshots")
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_path = f"screenshots/{item.name}_{timestamp}.png"
            driver.save_screenshot(screenshot_path)