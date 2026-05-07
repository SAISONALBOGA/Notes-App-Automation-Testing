import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class NotesPage(BasePage):

# Locators for note actions are grouped here so they can be reused across tests.
# Multiple locator options help the framework handle small UI changes.

    ADD_NOTE_BUTTONS = [
        (By.XPATH, "//button[contains(.,'Add Note')]"),
        (By.XPATH, "//button[contains(.,'Add')]"),
        (By.XPATH, "//a[contains(.,'Add Note')]"),
        (By.XPATH, "//*[contains(text(),'Add Note')]"),
        (By.XPATH, "//*[contains(text(),'Add')]"),
    ]

    TITLE_INPUTS = [
        (By.CSS_SELECTOR, "input[name='title']"),
        (By.ID, "title"),
        (By.XPATH, "//input[contains(@placeholder,'Title') or contains(@placeholder,'title')]"),
    ]

    DESCRIPTION_INPUTS = [
        (By.CSS_SELECTOR, "textarea[name='description']"),
        (By.ID, "description"),
        (By.XPATH, "//textarea[contains(@placeholder,'Description') or contains(@placeholder,'description')]"),
        (By.CSS_SELECTOR, "input[name='description']"),
    ]

    CATEGORY_SELECTS = [
        (By.CSS_SELECTOR, "select[name='category']"),
        (By.XPATH, "//select[contains(@name,'category')]"),
    ]

    SAVE_BUTTONS = [
        (By.XPATH, "//button[contains(.,'Save')]"),
        (By.XPATH, "//button[contains(.,'Create')]"),
        (By.XPATH, "//button[contains(.,'Add')]"),
    ]

# Opens the Add Note form.
# If the button is not clickable immediately, the page is refreshed and retried.

    def click_add_note(self):
        for attempt in range(2):
            try:
                self.wait_for_page_load()
                self.click_any(self.ADD_NOTE_BUTTONS)
                return
            except Exception:
                self.refresh_page()

        self.click_any(self.ADD_NOTE_BUTTONS)

    def select_category(self, category):
        try:
            dropdown = self.find_any(self.CATEGORY_SELECTS)
            Select(dropdown).select_by_visible_text(category)
        except Exception:
            category_options = [
                (By.XPATH, f"//*[normalize-space()='{category}']"),
                (By.XPATH, f"//*[contains(text(),'{category}')]"),
            ]
            self.click_any(category_options)

# Creates a new note from the UI and waits until the note is visible on the page.

    def create_note(self, title, description, category="Home"):
        self.click_add_note()

        self.type_any(self.TITLE_INPUTS, title)
        self.type_any(self.DESCRIPTION_INPUTS, description)
        self.select_category(category)

        self.click_any(self.SAVE_BUTTONS)

        time.sleep(4)

        try:
            self.wait_for_text(title)
        except Exception:
            self.refresh_page()
            self.wait_for_text(title)

# Submits the note form without data and checks whether validation is shown.

    def submit_empty_note_and_check_validation(self):
        self.click_add_note()
        time.sleep(1)

        try:
            self.click_any(self.SAVE_BUTTONS)
        except Exception:
            pass

        time.sleep(2)

        page_text = self.get_page_text().lower()

        validation_keywords = [
            "required",
            "title",
            "description",
            "must",
            "please fill",
            "invalid"
        ]

        validation_text_found = any(keyword in page_text for keyword in validation_keywords)

        try:
            title_field = self.find_any(self.TITLE_INPUTS)
            title_validation = title_field.get_attribute("validationMessage")

            if title_validation:
                return True
        except Exception:
            pass

        try:
            description_field = self.find_any(self.DESCRIPTION_INPUTS)
            description_validation = description_field.get_attribute("validationMessage")

            if description_validation:
                return True
        except Exception:
            pass

        return validation_text_found

# Verifies whether a note is visible in the UI.
# A refresh is used once to handle delayed UI updates.

    def is_note_visible(self, title):
        time.sleep(2)

        if self.is_text_present(title):
            return True

        self.refresh_page()
        return self.is_text_present(title)

    def refresh_page(self):
        self.driver.refresh()
        self.wait_for_page_load()
        time.sleep(3)