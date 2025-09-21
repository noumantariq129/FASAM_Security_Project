# FASAM Project - Fire and Security Alarm Monitoring System

This repository contains the core logic and tests for the sprinkler control module of the FASAM system, developed for the COM7113 Group Assignment.

## Key Features

- Defensive programming with rigorous input validation.
- Safety checks (e.g., zone occupancy) before dangerous actions.
- Graceful error handling and logging.
- Comprehensive unit tests.

## How to Run Tests

1. Ensure you have Python 3.x installed.
2. Clone this repository.
3. Run the tests from the command line:
   ```bash
   python -m unittest test_safe_sprinkler_controller.py -v
   ```
