# Locust Load Testing Project

## Overview
This project tests the homepage of a web application with 33 users, spawning at a rate of 1 user every 3 seconds, and maintaining all 33 users active for 6 minutes after spawning.

## Setup
1. **Install Python 3.6+**: Download from [python.org](https://www.python.org/downloads/).
2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Update configuration**:
   - Edit `common/config.py` to set the `HOST` variable to your application's URL (e.g., `HOST = "http://your-app.com"`).

## Running Tests
- **Local (with web UI)**:
   ```bash
   ./scripts/run_local.sh
   ```
   Open `http://localhost:8089`, set the host from `common/config.py`, and start the test.

- **Headless mode**:
   ```bash
   ./scripts/run_headless.sh
   ```

## Distributed Testing
1. Run master:
   ```bash
   locust --master
   ```
2. Run workers on other machines:
   ```bash
   locust --worker --master-host=<MASTER_IP>
   ```

## Extending the Project
- Add new scenarios in `scenarios/` (e.g., `api_tests.py`).
- Modify load shapes in `common/shapes.py` for custom patterns.
- Use `common/` for shared utilities (e.g., authentication).

## Results
- Web UI: View real-time stats at `http://localhost:8089`.
- Headless: Results are printed to the console and can be exported to CSV.
# locust_template
