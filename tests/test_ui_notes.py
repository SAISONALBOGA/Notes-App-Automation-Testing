import time

from config.config import TEST_EMAIL, TEST_PASSWORD, NOTE_CATEGORY
from pages.login_page import LoginPage
from pages.notes_page import NotesPage
from utils.performance_utils import log_ui_performance

# Verifies that the login page loads correctly and captures basic UI performance timing.

def test_login_page_is_displayed(driver):
    login_page = LoginPage(driver)

    login_page.open_login_page()

    assert login_page.is_login_page_displayed()

    metrics = driver.execute_script("""
        const nav = performance.getEntriesByType('navigation')[0];
        return {
            navigation_time_ms: nav.loadEventEnd - nav.startTime,
            dom_ready_time_ms: nav.domContentLoadedEventEnd - nav.startTime
        };
    """)

    log_ui_performance(
        "Login Page",
        metrics["navigation_time_ms"],
        metrics["dom_ready_time_ms"]
    )

# Verifies that a valid user can log in and reach the Notes page.

def test_successful_ui_login(driver):
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.login(TEST_EMAIL, TEST_PASSWORD)

    page_text = driver.page_source.lower()

    assert (
        "notes" in driver.current_url.lower()
        or "my notes" in page_text
        or "add note" in page_text
    )

# Creates a unique note from the UI and verifies that it appears in the notes list.

def test_create_note_through_ui(driver):
    login_page = LoginPage(driver)
    notes_page = NotesPage(driver)

    title = f"UI Automation Note {int(time.time())}"
    description = "Created using Selenium UI automation"

    login_page.open_login_page()
    login_page.login(TEST_EMAIL, TEST_PASSWORD)

    notes_page.create_note(title, description, NOTE_CATEGORY)

    assert notes_page.is_note_visible(title)

# Verifies that invalid credentials are handled properly by the application.

def test_invalid_ui_login_should_show_error(driver):
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.login_with_invalid_credentials(
        "wronguser@test.com",
        "wrongpassword123"
    )

    assert login_page.is_login_failed()


def test_create_empty_note_should_show_validation(driver):
    login_page = LoginPage(driver)
    notes_page = NotesPage(driver)

    login_page.open_login_page()
    login_page.login(TEST_EMAIL, TEST_PASSWORD)

    assert notes_page.submit_empty_note_and_check_validation()