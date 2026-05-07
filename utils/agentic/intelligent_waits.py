from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Central place for reusable wait methods used in UI automation.

class IntelligentWait:
    """
    Provides reusable intelligent waits for page load,
    element visibility, clickability, and text presence.
    """

    def __init__(self, driver, timeout=30):
        self.driver = driver
        self.timeout = timeout

    def wait_for_page_load(self):
        WebDriverWait(self.driver, self.timeout).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )

    def wait_for_visible(self, locator):
        return WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_clickable(self, locator):
        return WebDriverWait(self.driver, self.timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_for_text(self, text):
        return WebDriverWait(self.driver, self.timeout).until(
            lambda driver: text in driver.find_element("tag name", "body").text
        )