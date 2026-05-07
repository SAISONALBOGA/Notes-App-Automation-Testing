# Notes App UI + API Hybrid Automation Project

## Project Overview

This project is part of the Selenium Python Advanced Capstone Project. The application used for testing is the ExpandTesting Notes App.

The project is divided into three sections:

- Section 1: Manual testing
- Section 2: UI, API, and hybrid automation
- Section 3: Advanced automation features

The main purpose of this project is to validate the Notes App using manual test design, Selenium Python automation, API testing, hybrid UI and API testing, reporting, parallel execution, CI/CD integration, Docker Selenium Grid, agentic utilities, MCP support, and performance logging.

---

## Technology

```text
Selenium with Python - Pytest
```

---

## Application Under Test

### UI

```text
https://practice.expandtesting.com/notes/app
```

### API

```text
https://practice.expandtesting.com/notes/api/api-docs/
```

---

## Tools and Technologies Used

- Python
- Selenium WebDriver
- Pytest
- Requests library
- WebDriver Manager
- Pytest HTML Report
- Allure Pytest
- Pytest-xdist
- Pytest-rerunfailures
- Python-dotenv
- Docker Selenium Grid
- Jenkins
- GitLab CI/CD YAML

---

## Project Structure

```text
Notes_Automation_Project/
│
├── api/
│   ├── __init__.py
│   └── notes_api.py
│
├── config/
│   ├── __init__.py
│   └── config.py
│
├── demos/
│   ├── __init__.py
│   └── mcp_demo.py
│
├── docs/
│   └── SECTION_3_ADVANCED_FEATURES.md
│
├── pages/
│   ├── __init__.py
│   ├── base_page.py
│   ├── login_page.py
│   └── notes_page.py
│
├── reports/
│   ├── report.html
│   ├── parallel_report.html
│   ├── docker_grid_report.html
│   ├── docker_grid_parallel_report.html
│   ├── jenkins_report.html
│   ├── performance_log.csv
│   └── ui_performance_log.csv
│
├── screenshots/
│
├── tests/
│   ├── __init__.py
│   ├── test_api_notes.py
│   ├── test_e2e_notes.py
│   └── test_ui_notes.py
│
├── utils/
│   ├── __init__.py
│   ├── logger.py
│   ├── mcp_utils.py
│   ├── performance_utils.py
│   └── agentic/
│       ├── __init__.py
│       ├── auto_retry.py
│       ├── decision_rerun.py
│       ├── intelligent_waits.py
│       └── self_healing_locators.py
│
├── .env.example
├── .gitignore
├── .gitlab-ci.yml
├── conftest.py
├── docker-compose.yml
├── Jenkinsfile
├── pytest.ini
├── README.md
└── requirements.txt
```

---

## Section 1: Manual Testing

Section 1 contains the manual testing deliverables prepared before automation. This helped in understanding the application flow, identifying test scenarios, and mapping the requirements properly.

The manual testing workbook includes:

- Requirement breakdown
- Manual test plan
- Test scenarios
- Test cases
- Test data
- Test execution report
- Defect report
- Test summary report
- Requirement Traceability Matrix

Manual testing covers login, note creation, note editing, note deletion, API validation, UI and API synchronization, negative scenarios, and API response time validation.

### Manual Test Summary

```text
Total Requirements: 9
Additional Project Goal Coverage: 1
Total Test Scenarios: 10
Total Manual Test Cases: 15
Executed Test Cases: 15
Passed: 15
Failed: 0
Defects Logged: 0
```

---

## Section 2: Automation Framework

Section 2 contains the Selenium Python Pytest automation framework. The framework follows Page Object Model for UI automation and uses a separate API client layer for API testing.

### Automation Test Count

```text
UI Tests: 5
API Tests: 5
Hybrid E2E Tests: 2
Total Automation Tests: 12
```

### UI Automation Coverage

UI automation is implemented using Selenium WebDriver.

Covered UI scenarios:

- Login page display validation
- Successful login with valid credentials
- Create note through UI
- Invalid login validation
- Empty note validation

### API Automation Coverage

API automation is implemented using the Requests library.

Covered API scenarios:

- API login and token generation
- GET notes API validation
- API create, update, and delete note flow
- Invalid token validation
- Invalid note ID validation
- API response time logging

### Hybrid UI + API E2E Coverage

Hybrid E2E testing checks whether the UI and API layers are synchronized properly.

Covered E2E scenarios:

- Create a note from the UI and verify the same note in the API response
- Delete a note using the API and verify that it disappears from the UI after refresh

---

## Manual and Automation Coverage Alignment

The manual testing workbook contains 15 manual test cases, while the automation suite contains 12 automated test cases.

The automation suite focuses on the most important UI, API, and hybrid end-to-end flows. Some manual test cases are combined in automation to keep the framework clean and reusable. For example, API login and GET notes validation are handled together in one API test, while API create, update, and delete are handled in one complete API flow.

One difference is that the manual test plan includes UI edit note validation. In the current automation project, update functionality is covered through the API update flow, not as a separate UI edit test. So the manual and automation coverage are aligned at requirement level, but they are not a strict one-to-one mapping between all 15 manual cases and 12 automation tests.

---

## Section 3: Advanced Automation Features

Section 3 extends the same automation framework with advanced automation capabilities.

Implemented advanced features:

- Parallel execution using pytest-xdist
- Per-test WebDriver instance using Pytest fixture
- Docker Selenium Grid execution
- Jenkins CI/CD pipeline
- GitLab CI/CD YAML
- HTML and Allure reporting
- Screenshot capture on UI failure
- Agentic automation utility layer
- MCP support layer
- API and UI performance logging

Detailed Section 3 notes are maintained in:

```text
docs/SECTION_3_ADVANCED_FEATURES.md
```

---

## Environment Setup

Create a `.env` file in the project root. A sample file is available as `.env.example`.

```env
BASE_URL=https://practice.expandtesting.com/notes/app
API_BASE_URL=https://practice.expandtesting.com/notes/api
TEST_EMAIL=your_email_here
TEST_PASSWORD=your_password_here
NOTE_CATEGORY=Home
HEADLESS=false
```

Do not push the real `.env` file to GitLab because it contains credentials.

---

## Installation

Open the project folder in VS Code and activate the virtual environment:

```bash
venv\Scripts\activate
```

Install dependencies if required:

```bash
pip install -r requirements.txt
```

---

## Local Execution

Before running tests locally, clear Docker Grid mode:

```bash
set SELENIUM_GRID_URL=
```

Run all 12 test cases locally:

```bash
pytest -v --html=reports/report.html --self-contained-html
```

Run tests by module:

```bash
pytest tests/test_ui_notes.py -v
pytest tests/test_api_notes.py -v
pytest tests/test_e2e_notes.py -v
```

Generated local report:

```text
reports/report.html
```

---

## Parallel Execution

Run all test cases in parallel using two Pytest workers:

```bash
pytest -n 2 -v --html=reports/parallel_report.html --self-contained-html
```

The `-n 2` option is used to run the test suite with two parallel workers.

Generated parallel report:

```text
reports/parallel_report.html
```

---

## Docker Selenium Grid Execution

Docker Selenium Grid is configured using `docker-compose.yml`. The setup contains one Selenium Hub and two Chrome nodes.

Start Docker Grid:

```bash
docker compose up -d
```

Check running containers:

```bash
docker ps
```

Useful Grid links:

```text
Grid UI:        http://localhost:4444/ui
Grid Status:    http://localhost:4444/status
Chrome Node 1:  http://localhost:7901
Chrome Node 2:  http://localhost:7902
noVNC Password: secret
```

Set the Grid URL:

```bash
set SELENIUM_GRID_URL=http://localhost:4444
```

Run all 12 test cases in Docker Grid mode:

```bash
pytest -v --html=reports/docker_grid_report.html --self-contained-html
```

Run all 12 test cases in Docker Grid parallel mode:

```bash
pytest -n 2 -v --html=reports/docker_grid_parallel_report.html --self-contained-html
```

Stop Docker Grid after execution:

```bash
docker compose down
```

Generated Docker reports:

```text
reports/docker_grid_report.html
reports/docker_grid_parallel_report.html
```

Note: API tests use the Requests library and do not open a browser. UI and E2E tests use Selenium WebDriver. When `SELENIUM_GRID_URL` is set, browser-based tests run through Docker Selenium Grid.

---

## Allure Report

Generate Allure results:

```bash
pytest -v --alluredir=reports/allure-results
```

Generate Allure HTML report:

```bash
allure generate reports/allure-results -o reports/allure-report --clean
```

Open Allure report:

```bash
allure open reports/allure-report
```

Allure output locations:

```text
reports/allure-results/
reports/allure-report/
```

---

## Performance Engineering

Basic performance logging is added for both API and UI layers.

API performance log:

```text
reports/performance_log.csv
```

UI performance log:

```text
reports/ui_performance_log.csv
```

API performance is captured for GET `/notes`. UI performance captures navigation time and DOM readiness time for the login page. These CSV files are used as simple trend logs for performance observation.

---

## MCP Support

MCP support is added as a framework extension using:

```text
utils/mcp_utils.py
demos/mcp_demo.py
```

MCP support covers:

- Test data generation
- Failure analysis suggestions
- Locator improvement suggestions

Run MCP demo:

```bash
python -m demos.mcp_demo
```

The MCP demo is not part of the main Pytest test count. The automation suite remains at 12 test cases.

---

## Agentic Automation Support

Agentic automation utilities are added under:

```text
utils/agentic/
```

The agentic support layer includes:

- Self-healing locator helper
- Auto-retry helper
- Intelligent waits helper
- Decision-based rerun helper

The framework also uses Selenium explicit waits and `pytest-rerunfailures` to handle temporary UI timing issues and flaky steps.

---

## CI/CD Integration

CI/CD support is included through:

```text
Jenkinsfile
.gitlab-ci.yml
```

The Jenkins pipeline was executed successfully and covers:

1. Checkout or use source code
2. Install Python dependencies
3. Run automation tests in parallel using pytest-xdist
4. Generate HTML and Allure results
5. Archive reports, screenshots, and logs as artifacts

The GitLab CI/CD YAML file is also added as part of the CI/CD deliverable.

Credentials such as `TEST_EMAIL` and `TEST_PASSWORD` should be configured using Jenkins credentials or GitLab CI/CD variables. They should not be written directly in the pipeline files.

---

## Reports and Output Files

Important output files:

```text
reports/report.html
reports/parallel_report.html
reports/docker_grid_report.html
reports/docker_grid_parallel_report.html
reports/jenkins_report.html
reports/performance_log.csv
reports/ui_performance_log.csv
reports/allure-results/
reports/allure-report/
```

Failure screenshots are stored in:

```text
screenshots/
```

---

## Final Deliverables

The project deliverables include:

- Section 1 manual testing workbook
- Requirement breakdown
- Manual test plan
- Test scenarios
- Test cases
- Requirement Traceability Matrix
- Selenium Python Pytest automation project
- UI automation tests
- API automation tests
- Hybrid UI + API E2E tests
- Pytest HTML reports
- Allure results and Allure HTML report
- Parallel execution reports
- Docker Selenium Grid configuration and reports
- Jenkinsfile
- GitLab CI/CD YAML file
- Performance logs
- Agentic automation utilities
- MCP support utilities
- Section 3 documentation
- README documentation

---

## Final Result

Latest successful execution status:

```text
Test Cases: 12
Passed: 12
Failed: 0
```

The project validates the Notes App through manual testing, UI automation, API automation, hybrid UI and API verification, reporting, parallel execution, CI/CD integration, Docker Grid execution, MCP support, agentic utilities, and performance logging.