import requests

from config.config import API_BASE_URL, TEST_EMAIL, TEST_PASSWORD

# Reusable API client for Notes App endpoints.
# This class keeps API login, note operations, and negative API calls in one place.

class NotesAPI:
    def __init__(self):
        self.base_url = API_BASE_URL
        self.token = None

# Login through API and store the token for further authenticated requests.

    def login(self):
        url = f"{self.base_url}/users/login"

        payload = {
            "email": TEST_EMAIL,
            "password": TEST_PASSWORD
        }

        response = requests.post(url, data=payload)
        response.raise_for_status()

        response_json = response.json()
        self.token = response_json["data"]["token"]

        return self.token

# API endpoints need an authentication token, so headers are prepared here.

    def get_headers(self):
        if not self.token:
            self.login()

        return {
            "x-auth-token": self.token
        }

    def get_notes(self):
        url = f"{self.base_url}/notes"
        return requests.get(url, headers=self.get_headers())

    def create_note(self, title, description, category="Home"):
        url = f"{self.base_url}/notes"

        payload = {
            "title": title,
            "description": description,
            "category": category
        }

        return requests.post(url, data=payload, headers=self.get_headers())

    def update_note(self, note_id, title, description, category="Home", completed=False):
        url = f"{self.base_url}/notes/{note_id}"

        payload = {
            "title": title,
            "description": description,
            "category": category,
            "completed": str(completed).lower()
        }

        return requests.put(url, data=payload, headers=self.get_headers())

    def delete_note(self, note_id):
        url = f"{self.base_url}/notes/{note_id}"
        return requests.delete(url, headers=self.get_headers())

# Searches the notes list and returns the note that matches the given title.
# This is mainly used in UI + API end-to-end validation.

    def find_note_by_title(self, title):
        response = self.get_notes()
        response.raise_for_status()

        notes = response.json().get("data", [])

        for note in notes:
            if note.get("title") == title:
                return note

        return None

    def get_notes_with_invalid_token(self):
        url = f"{self.base_url}/notes"

        headers = {
            "x-auth-token": "invalid_token_123"
        }

        return requests.get(url, headers=headers)

    def delete_note_with_invalid_id(self):
        url = f"{self.base_url}/notes/1234567890abcdef"
        return requests.delete(url, headers=self.get_headers())