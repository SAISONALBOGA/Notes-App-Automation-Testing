import time

from api.notes_api import NotesAPI
from config.config import TEST_EMAIL, TEST_PASSWORD, NOTE_CATEGORY
from pages.login_page import LoginPage
from pages.notes_page import NotesPage

# Creates a note from the UI and verifies the same note through the API.
# This confirms UI to API synchronization.

def test_ui_created_note_should_appear_in_api(driver):
    login_page = LoginPage(driver)
    notes_page = NotesPage(driver)
    api = NotesAPI()

    title = f"E2E UI API Note {int(time.time())}"
    description = "Created from UI and verified using API"

    login_page.open_login_page()
    login_page.login(TEST_EMAIL, TEST_PASSWORD)

    notes_page.create_note(title, description, NOTE_CATEGORY)

    api.login()
    note = api.find_note_by_title(title)

    assert note is not None
    assert note["title"] == title
    assert note["description"] == description
    assert note["category"] == NOTE_CATEGORY

# Deletes a UI-created note through the API and verifies that it disappears from the UI.
# This confirms API to UI synchronization.

def test_delete_note_using_api_and_verify_in_ui(driver):
    login_page = LoginPage(driver)
    notes_page = NotesPage(driver)
    api = NotesAPI()

    title = f"E2E Delete Note {int(time.time())}"
    description = "This note will be deleted using API"

    login_page.open_login_page()
    login_page.login(TEST_EMAIL, TEST_PASSWORD)

    notes_page.create_note(title, description, NOTE_CATEGORY)
    assert notes_page.is_note_visible(title)

    api.login()
    note = api.find_note_by_title(title)

    assert note is not None

    delete_response = api.delete_note(note["id"])
    assert delete_response.status_code == 200

    notes_page.refresh_page()

    assert not notes_page.is_note_visible(title)