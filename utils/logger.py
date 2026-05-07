import logging
import os

# Creates a common logger for the automation framework.
# Logs are written into the reports folder for debugging and execution tracking.

def get_logger(name="automation_logger"):
    os.makedirs("reports", exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        file_handler = logging.FileHandler("reports/automation.log")
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger