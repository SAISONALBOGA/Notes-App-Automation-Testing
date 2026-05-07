import csv
import os
from datetime import datetime

# Stores API response time details in a CSV file for trend observation.

def log_api_performance(endpoint, response_time, status_code):
    os.makedirs("reports", exist_ok=True)

    file_path = "reports/performance_log.csv"
    file_exists = os.path.isfile(file_path)

    with open(file_path, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "timestamp",
                "endpoint",
                "response_time_seconds",
                "status_code"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            endpoint,
            round(response_time, 3),
            status_code
        ])

# Stores UI navigation and DOM readiness timing in a CSV file.

def log_ui_performance(page_name, navigation_time_ms, dom_ready_time_ms):
    os.makedirs("reports", exist_ok=True)

    file_path = "reports/ui_performance_log.csv"
    file_exists = os.path.isfile(file_path)

    with open(file_path, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "timestamp",
                "page_name",
                "navigation_time_ms",
                "dom_ready_time_ms"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            page_name,
            round(navigation_time_ms, 2),
            round(dom_ready_time_ms, 2)
        ])
        
# Captures browser performance timing using JavaScript and writes it to the UI performance log.

def capture_ui_performance(driver, page_name):
    performance_data = driver.execute_script("""
        const nav = performance.getEntriesByType('navigation')[0];

        if (nav) {
            return {
                navigation_time_ms: nav.loadEventEnd - nav.startTime,
                dom_ready_time_ms: nav.domContentLoadedEventEnd - nav.startTime
            };
        }

        const timing = window.performance.timing;

        return {
            navigation_time_ms: timing.loadEventEnd - timing.navigationStart,
            dom_ready_time_ms: timing.domContentLoadedEventEnd - timing.navigationStart
        };
    """)

    navigation_time = performance_data.get("navigation_time_ms", 0)
    dom_ready_time = performance_data.get("dom_ready_time_ms", 0)

    if navigation_time < 0:
        navigation_time = 0

    if dom_ready_time < 0:
        dom_ready_time = 0

    log_ui_performance(page_name, navigation_time, dom_ready_time)

    return navigation_time, dom_ready_time