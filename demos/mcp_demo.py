from utils.mcp_utils import (
    MCPTestDataGenerator,
    MCPFailureAnalyzer,
    MCPLocatorAdvisor
)

# Runs a small MCP demo without adding extra Pytest test cases.
# This keeps the main automation test count unchanged.

def run_mcp_demo():
    print("MCP Test Data Generation:")
    print(MCPTestDataGenerator.generate_note_data())

    print("\nMCP Failure Analysis:")
    print(MCPFailureAnalyzer.analyze_failure("TimeoutException: element not clickable"))

    print("\nMCP Locator Suggestions:")
    print(MCPLocatorAdvisor.suggest_locators("add_note_button"))


if __name__ == "__main__":
    run_mcp_demo()