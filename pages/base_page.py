from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# BasePage contains common Selenium actions used by all page classes.
# Keeping these methods here avoids repeating wait, click, and typing logic.

class BasePage:
    def __init__(self, driver, timeout=60):
        self.driver = driver
        self.timeout = timeout

    def open_url(self, url):
        self.driver.get(url)
        self.wait_for_page_load()

    def wait_for_page_load(self):
        WebDriverWait(self.driver, self.timeout).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )

# Tries multiple locators for the same element.
# This improves stability if one locator does not work.

    def find_any(self, locators):
        last_error = None

        for locator in locators:
            try:
                return WebDriverWait(self.driver, self.timeout).until(
                    EC.presence_of_element_located(locator)
                )
            except Exception as error:
                last_error = error

        raise last_error

# Clicks an element using the first working locator.
# If normal click fails, JavaScript click is used as a fallback.

    def click_any(self, locators):
        last_error = None

        for locator in locators:
            try:
                element = WebDriverWait(self.driver, self.timeout).until(
                    EC.element_to_be_clickable(locator)
                )
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center'});", element
                )
                element.click()
                return
            except Exception as error:
                last_error = error

                try:
                    element = self.driver.find_element(*locator)
                    self.driver.execute_script(
                        "arguments[0].scrollIntoView({block: 'center'});", element
                    )
                    self.driver.execute_script("arguments[0].click();", element)
                    return
                except Exception:
                    pass

        raise last_error

    def type_any(self, locators, text):
        element = self.find_any(locators)
        element.clear()
        element.send_keys(text)

    def get_page_text(self):
        return self.driver.find_element("tag name", "body").text

    def is_text_present(self, text):
        return text in self.get_page_text()

# Waits until the expected text appears on the page.
# This is useful after creating or deleting notes.

    def wait_for_text(self, text):
        WebDriverWait(self.driver, self.timeout).until(
            lambda driver: text in driver.find_element("tag name", "body").text
        )