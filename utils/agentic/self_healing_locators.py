from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Tries alternate locators when the first locator is not found.

class SelfHealingLocator:
    """
    Tries multiple locator strategies for the same element.
    If one locator fails, the next locator is attempted.
    """

    def __init__(self, driver, timeout=30):
        self.driver = driver
        self.timeout = timeout

    def find_element(self, locators):
        last_exception = None

        for locator in locators:
            try:
                return WebDriverWait(self.driver, self.timeout).until(
                    EC.presence_of_element_located(locator)
                )
            except Exception as exception:
                last_exception = exception

        raise last_exception

    def click_element(self, locators):
        last_exception = None

        for locator in locators:
            try:
                element = WebDriverWait(self.driver, self.timeout).until(
                    EC.element_to_be_clickable(locator)
                )
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center'});", element
                )
                element.click()
                return True
            except Exception as exception:
                last_exception = exception

        raise last_exception