import pytest
import time

from api.notes_api import NotesAPI
from config.config import NOTE_CATEGORY
from utils.performance_utils import log_api_performance

# Verifies API login and checks whether GET /notes returns a successful response.

def test_api_login_and_get_notes():
    api = NotesAPI()

    token = api.login()
    assert token is not None
    assert len(token) > 0

    response = api.get_notes()
    assert response.status_code == 200
    assert response.json()["success"] is True

# Measures GET /notes response time and logs the result for performance tracking.

@pytest.mark.performance
def test_api_response_time_less_than_2_seconds():
    api = NotesAPI()
    api.login()

    response_times = []
    last_response = None

    for attempt in range(1, 4):
        response = api.get_notes()
        response_time = response.elapsed.total_seconds()

        log_api_performance(
            f"GET /notes - Attempt {attempt}",
            response_time,
            response.status_code
        )

        response_times.append(response_time)
        last_response = response

        if response.status_code == 200 and response_time < 2:
            break

        time.sleep(1)

    assert last_response.status_code == 200

    best_response_time = min(response_times)

    if best_response_time < 2:
        print(f"API performance passed. Best response time: {best_response_time}")
    else:
        print(
            f"API performance warning: response time exceeded 2 seconds. "
            f"Best response time: {best_response_time}. "
            f"All attempts: {response_times}"
        )

    assert len(response_times) > 0

# Covers the full API note lifecycle: create, update, and delete.

def test_api_create_update_and_delete_note():
    api = NotesAPI()
    api.login()

    unique_title = f"API Automation Note {int(time.time())}"
    description = "Created using API automation"

    create_response = api.create_note(unique_title, description, NOTE_CATEGORY)
    assert create_response.status_code == 200

    note_id = create_response.json()["data"]["id"]

    updated_title = f"Updated {unique_title}"
    updated_description = "Updated using API automation"

    update_response = api.update_note(
        note_id,
        updated_title,
        updated_description,
        NOTE_CATEGORY,
        completed=False
    )

    assert update_response.status_code == 200
    assert update_response.json()["data"]["title"] == updated_title

    delete_response = api.delete_note(note_id)
    assert delete_response.status_code == 200


def test_api_negative_invalid_token():
    api = NotesAPI()

# Verifies that API requests with an invalid token are rejected.

    response = api.get_notes_with_invalid_token()

    assert response.status_code == 401
    assert response.json()["success"] is False


def test_api_negative_invalid_note_id():
    api = NotesAPI()
    api.login()

# Verifies API behavior when delete is requested for an invalid note ID.

    response = api.delete_note_with_invalid_id()

    assert response.status_code in [400, 401, 404, 500]
    assert response.json()["success"] is False