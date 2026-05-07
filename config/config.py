import os
from dotenv import load_dotenv

# Load application URLs and test credentials from the .env file.
# Default URLs are kept here so the framework can still run if some values are missing.

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://practice.expandtesting.com/notes/app")
LOGIN_URL = f"{BASE_URL}/login"

API_BASE_URL = os.getenv("API_BASE_URL", "https://practice.expandtesting.com/notes/api")

# Test credentials are read from environment variables to avoid hardcoding sensitive data.

TEST_EMAIL = os.getenv("TEST_EMAIL")
TEST_PASSWORD = os.getenv("TEST_PASSWORD")

NOTE_CATEGORY = os.getenv("NOTE_CATEGORY", "Home")

NOTE_TITLE = "Capstone Automation Note"
NOTE_DESCRIPTION = "Created using Selenium Python Pytest automation"

UPDATED_NOTE_TITLE = "Updated Capstone Automation Note"
UPDATED_NOTE_DESCRIPTION = "Updated using automation script"