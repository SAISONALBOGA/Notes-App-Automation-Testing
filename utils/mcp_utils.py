import time
from selenium.webdriver.common.by import By

# Generates dynamic test data that can later be extended with LLM-based input generation.

class MCPTestDataGenerator:
    """
    MCP support for LLM-powered test data generation.
    """

    @staticmethod
    def generate_note_data(category="Home"):
        timestamp = int(time.time())

        return {
            "title": f"MCP Generated Note {timestamp}",
            "description": "This note data is generated through the MCP support layer.",
            "category": category
        }

# Gives simple failure analysis suggestions based on common automation error messages.

class MCPFailureAnalyzer:
    """
    MCP support for LLM-assisted failure analysis.
    """

    @staticmethod
    def analyze_failure(error_message):
        error_message = str(error_message).lower()

        if "timeout" in error_message:
            return "Possible reason: Page or element took more time to load. Suggestion: Increase wait or check locator."

        if "no such element" in error_message:
            return "Possible reason: Locator may be incorrect. Suggestion: Add alternate locator strategy."

        if "stale element" in error_message:
            return "Possible reason: DOM changed after locating element. Suggestion: Re-locate the element before action."

        if "connection" in error_message or "refused" in error_message:
            return "Possible reason: Selenium Grid or API may not be running. Suggestion: Check Docker/Grid/API status."

        return "Unknown issue. Suggestion: Check logs, screenshots, and report details."

# Provides alternate locator suggestions for important UI elements.

class MCPLocatorAdvisor:
    """
    MCP support for locator improvement suggestions.
    """

    @staticmethod
    def suggest_locators(element_name):
        element_name = element_name.lower()

        locator_bank = {
            "login_email": [
                (By.ID, "email"),
                (By.NAME, "email"),
                (By.CSS_SELECTOR, "input[type='email']")
            ],
            "login_password": [
                (By.ID, "password"),
                (By.NAME, "password"),
                (By.CSS_SELECTOR, "input[type='password']")
            ],
            "login_button": [
                (By.XPATH, "//button[contains(.,'Login')]"),
                (By.XPATH, "//button[contains(.,'Sign in')]"),
                (By.CSS_SELECTOR, "button[type='submit']")
            ],
            "add_note_button": [
                (By.XPATH, "//button[contains(.,'Add Note')]"),
                (By.XPATH, "//button[contains(.,'Add')]"),
                (By.XPATH, "//*[contains(text(),'Add Note')]")
            ],
            "note_title": [
                (By.NAME, "title"),
                (By.ID, "title"),
                (By.XPATH, "//input[contains(@placeholder,'Title')]")
            ],
            "note_description": [
                (By.NAME, "description"),
                (By.ID, "description"),
                (By.XPATH, "//textarea[contains(@placeholder,'Description')]")
            ]
        }

        return locator_bank.get(element_name, [])