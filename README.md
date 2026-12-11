# SmileCheck Your Digital Oral Health Prototype

SmileCheck is a browser-based educational digital-health prototype demonstrating an input → inference → output/visualisation workflow.

## Features
- HTML/CSS/JavaScript oral-health questionnaire.
- FastAPI backend with validated JSON input.
- Transparent Python rule-based educational classification.
- Prevention suggestions and safety disclaimer.
- Dashboard endpoint reading the included 300-row synthetic CSV.
- D3.js charts for synthetic population summaries.
- Automated API tests.

## Important limitations
The assessment score is educational only. It is not a diagnosis, validated clinical prediction, or substitute for dental care. The included CSV is fictional synthetic data; percentages must not be presented as real population prevalence. Individual questionnaire answers are not saved by this prototype.

## Project structure
- `main.py`: FastAPI endpoints and inference rules
- `static/`: HTML, CSS and JavaScript frontend
- `data/sample_population.csv`: synthetic dashboard dataset
- `tests/test_api.py`: API tests
- `omarchy-plugin/`: desktop launcher integration scripts and documentation

## Run on macOS (clone from GitHub)

These instructions download the project directly from GitHub using Terminal.

1. Open **Terminal**. You can press **Command (⌘) + Space**, type `Terminal`, and press **Enter**.
2. Check that Git is installed:
   ```bash
   git --version
   ```
   If macOS offers to install Command Line Developer Tools, choose **Install** and wait for it to finish. Then run `git --version` again.
3. Clone the repository. Copy and run this command exactly:
   ```bash
   git clone https://github.com/UmeimaAhmed/SmileCheck.git
   ```
   Do not enter the URL on its own; it must follow the `git clone` command.
4. Move into the downloaded project folder:
   ```bash
   cd SmileCheck
   ```
5. Check that the project files are present:
   ```bash
   ls
   ```
   You should see files such as `main.py`, `requirements.txt`, and the `static`, `data`, and `tests` folders.
6. Check that Python 3 is available:
   ```bash
   python3 --version
   ```
   Use Python 3.10 or newer.
7. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
8. Install the project dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
9. Start the SmileCheck server:
   ```bash
   python -m uvicorn main:app --reload
   ```
10. Open your browser and visit **http://127.0.0.1:8000**.

Keep Terminal open while using the app. To stop the server, return to Terminal and press **Control + C**.

### Check that it is working
- Website: http://127.0.0.1:8000
- API health: http://127.0.0.1:8000/api/health
- API documentation: http://127.0.0.1:8000/docs
- Dashboard data: http://127.0.0.1:8000/api/stats

### Get later updates
After the first clone, open Terminal and run:
```bash
cd SmileCheck
git pull
```
If you open a new Terminal window, first use `cd SmileCheck` to enter the project folder. If you have an active server, stop it with **Control + C** before updating.

## Run on ChromeOS
1. Enable Settings → Advanced → Developers → Linux development environment.
2. Open Linux Terminal and enter the extracted project directory.
3. Run:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   python -m uvicorn main:app --host 0.0.0.0 --port 8000
   ```
4. Open http://localhost:8000 in Chrome.

## Verify
- Website: http://localhost:8000
- API health: http://localhost:8000/api/health
- API docs: http://localhost:8000/docs
- Dashboard JSON: http://localhost:8000/api/stats

## Architecture
Browser form → JavaScript POST /api/assess → FastAPI/Pydantic validation → Python rule classification → result rendered in browser. Dashboard JavaScript requests /api/stats; FastAPI reads data/sample_population.csv; D3.js draws charts.

## Omarchy packaging
The `omarchy-plugin/` directory contains a standard per-user XDG desktop launcher integration. It is not verified as a native Tryomarchy plugin-manager package. Test it on the target Omarchy installation and confirm any course-specific plugin manifest requirements before submission.
