# SmileCheck — FastAPI digital health prototype

A small educational oral-health web application demonstrating an input → inference → output architecture.

## Scope and safety
- The questionnaire returns a transparent, rule-based educational indicator.
- It is not a clinically validated risk score, diagnosis, or substitute for dental care.
- The dashboard uses fictional synthetic records. Do not present its percentages as real epidemiological estimates.
- Individual questionnaire responses are processed in memory and are not saved to a database.

## Included
- static/index.html: frontend questionnaire and dashboard.
- static/style.css: responsive styling.
- static/app.js: browser API calls and D3 charts.
- main.py: FastAPI endpoints, validation, classification and summary statistics.
- data/sample_population.csv: synthetic sample records.
- tests/test_api.py: basic API tests.
- install_plugin.sh and run-smilecheck.sh: Omarchy/Linux launcher integration starter.

## Run without VS Code or Omarchy
Requires Python 3.10 or newer.

### Windows
1. Extract the ZIP.
2. Open the extracted folder in File Explorer.
3. Click the address bar, type cmd, and press Enter.
4. Run: py -m venv .venv
5. Run: .venv\Scripts\activate
6. Run: py -m pip install -r requirements.txt
7. Run: py -m uvicorn main:app --reload
8. Open http://127.0.0.1:8000

### macOS, Linux or Chromebook Linux
1. python3 -m venv .venv
2. source .venv/bin/activate
3. python -m pip install -r requirements.txt
4. python -m uvicorn main:app --reload
5. Open http://127.0.0.1:8000

## API checks
- http://127.0.0.1:8000/api/health
- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/api/stats

D3.js loads from its public CDN, so charts need internet access.

## Architecture
1. Browser collects answers in an HTML form.
2. JavaScript sends JSON to POST /api/assess.
3. FastAPI validates input with Pydantic.
4. Python rules return an educational category and suggestions.
5. JavaScript displays the result.
6. Dashboard JavaScript requests synthetic aggregates from GET /api/stats and draws D3 charts.

## Omarchy launcher
On a compatible Omarchy/Linux system, create .venv and install requirements first, then run bash install_plugin.sh. Search for SmileCheck Oral Health in the application launcher. Remove it with bash install_plugin.sh --uninstall. Check any additional instructor-specific Tryomarchy packaging requirements.
