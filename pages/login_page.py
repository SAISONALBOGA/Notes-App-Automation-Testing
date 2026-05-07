from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
import time

from config.config import BASE_URL, LOGIN_URL
from pages.base_page import BasePage


class LoginPage(BasePage):

# Multiple locator options are maintained to make login actions more stable.
# If one locator fails, the framework can try another one.

    EMAIL_INPUTS = [
        (By.CSS_SELECTOR, "[data-testid='login-email']"),
        (By.ID, "email"),
        (By.NAME, "email"),
        (By.CSS_SELECTOR, "input[type='email']"),
        (By.XPATH, "//input[contains(@placeholder,'Email') or contains(@placeholder,'email')]"),
    ]

    PASSWORD_INPUTS = [
        (By.CSS_SELECTOR, "[data-testid='login-password']"),
        (By.ID, "password"),
        (By.NAME, "password"),
        (By.CSS_SELECTOR, "input[type='password']"),
        (By.XPATH, "//input[contains(@placeholder,'Password') or contains(@placeholder,'password')]"),
    ]

    LOGIN_BUTTONS = [
        (By.CSS_SELECTOR, "[data-testid='login-submit']"),
        (By.CSS_SELECTOR, "button[type='submit']"),
        (By.XPATH, "//button[contains(normalize-space(),'Login')]"),
        (By.XPATH, "//input[@type='submit']"),
    ]

    LOGIN_LINKS = [
        (By.XPATH, "//a[contains(normalize-space(),'Login')]"),
        (By.XPATH, "//button[contains(normalize-space(),'Login')]"),
        (By.CSS_SELECTOR, "a[href*='login']"),
    ]

# Opens the login page directly.
# If the direct login URL does not load as expected, it falls back to the main app URL.

    def open_login_page(self):
        self.open_url(LOGIN_URL)

        try:
            self.find_any(self.EMAIL_INPUTS)
            return
        except Exception:
            self.open_url(BASE_URL)
            self.click_any(self.LOGIN_LINKS)
            self.find_any(self.EMAIL_INPUTS)

    def is_login_page_displayed(self):
        self.open_login_page()

        email_field = self.find_any(self.EMAIL_INPUTS)
        password_field = self.find_any(self.PASSWORD_INPUTS)

        return email_field.is_displayed() and password_field.is_displayed()

# Performs valid login and waits until the Notes page is loaded.

    def login(self, email, password):
        email_field = self.find_any(self.EMAIL_INPUTS)
        email_field.clear()
        email_field.send_keys(email)

        password_field = self.find_any(self.PASSWORD_INPUTS)
        password_field.clear()
        password_field.send_keys(password)

        try:
            self.click_any(self.LOGIN_BUTTONS)
        except Exception:
            password_field.send_keys(Keys.ENTER)

        WebDriverWait(self.driver, 25).until(
            lambda driver: "notes" in driver.current_url.lower()
            or "my notes" in driver.page_source.lower()
            or "add note" in driver.page_source.lower()
        )

    def login_with_invalid_credentials(self, email, password):
        email_field = self.find_any(self.EMAIL_INPUTS)
        email_field.clear()
        email_field.send_keys(email)

        password_field = self.find_any(self.PASSWORD_INPUTS)
        password_field.clear()
        password_field.send_keys(password)

        try:
            self.click_any(self.LOGIN_BUTTONS)
        except Exception:
            password_field.send_keys(Keys.ENTER)

        time.sleep(3)

# Checks whether invalid login stayed on the login page or displayed an error message.

    def is_login_failed(self):
        page_text = self.driver.page_source.lower()
        current_url = self.driver.current_url.lower()

        error_keywords = [
            "incorrect",
            "invalid",
            "error",
            "wrong",
            "failed",
            "unauthorized"
        ]

        error_message_found = any(keyword in page_text for keyword in error_keywords)

        still_on_login_page = (
            "login" in current_url
            or "add note" not in page_text
            and "my notes" not in page_text
        )

        return error_message_found or still_on_login_page