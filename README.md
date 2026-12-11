# SmileCheck — Digital Oral Health Prototype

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

## Run on Windows

You can run SmileCheck using either **Command Prompt (CMD)** or **Windows PowerShell**. Both methods use Python 3.10 or newer.

### 1. Install the prerequisites
1. Install **Git for Windows** from [https://git-scm.com/download/win](https://git-scm.com/download/win).
2. Install **Python 3.10 or newer** from [https://www.python.org/downloads/windows/](https://www.python.org/downloads/windows/). During installation, select **Add python.exe to PATH** if the option is shown.
3. Open a new CMD or PowerShell window and check the installations:
   ```cmd
   git --version
   py --version
   ```
   If `py` is unavailable, try `python --version`. If neither command works, check that Python was installed and added to PATH.

### 2. Clone the repository
Open **Command Prompt** (press the Windows key, type `cmd`, and open Command Prompt) or open PowerShell. Run:
```cmd
git clone https://github.com/UmeimaAhmed/SmileCheck.git
cd SmileCheck
dir
```
The project folder should contain `main.py`, `requirements.txt`, and the `static`, `data`, and `tests` folders.

### 3. Create a virtual environment

**For Command Prompt (CMD):**

Run:
```cmd
py -3 -m venv .venv
.venv\Scripts\activate.bat
```

If `py` is unavailable but `python` works, use:
```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

**For Windows PowerShell:**

Run:
```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation with an execution-policy message, run this in the same PowerShell window:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```
Then activate the environment again:
```powershell
.\.venv\Scripts\Activate.ps1
```
This changes the policy only for the current PowerShell session. CMD users do not need this step.

### 4. Install dependencies
With the virtual environment active in either CMD or PowerShell, run:
```cmd
python -m pip install -r requirements.txt
```

### 5. Start SmileCheck
Run:
```cmd
python -m uvicorn main:app --reload
```
Keep the terminal window open while using the app. Open a browser and visit **http://127.0.0.1:8000**.

To stop the server, return to the terminal window and press **Ctrl + C**.

### 6. Check that it is working
- Website: http://127.0.0.1:8000
- API health: http://127.0.0.1:8000/api/health
- API documentation: http://127.0.0.1:8000/docs
- Dashboard data: http://127.0.0.1:8000/api/stats

### Get later updates
Stop the running server with **Ctrl + C**, then in CMD or PowerShell run:
```cmd
cd SmileCheck
git pull
```
Activate the virtual environment again:

- **CMD:** `.venv\Scripts\activate.bat`
- **PowerShell:** `.\.venv\Scripts\Activate.ps1`

Then restart the server:
```cmd
python -m uvicorn main:app --reload
```

## Run on macOS

These instructions use Terminal.

1. Open **Terminal**. Press **Command (⌘) + Space**, type `Terminal`, and press **Enter**.
2. Check that Git is installed:
   ```bash
   git --version
   ```
   If macOS offers to install Command Line Developer Tools, choose **Install** and wait for it to finish. Then run `git --version` again.
3. Clone the repository and enter the project folder:
   ```bash
   git clone https://github.com/UmeimaAhmed/SmileCheck.git
   cd SmileCheck
   ```
4. Check that Python 3 is available:
   ```bash
   python3 --version
   ```
   Use Python 3.10 or newer.
5. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
6. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
7. Start the server:
   ```bash
   python -m uvicorn main:app --reload
   ```
8. Open **http://127.0.0.1:8000** in your browser.

Keep Terminal open while using the app. Stop the server with **Control + C**.

### Get later updates
Stop the server, then run:
```bash
cd SmileCheck
git pull
source .venv/bin/activate
python -m uvicorn main:app --reload
```

## Run on ChromeOS
1. Enable Settings → Advanced → Developers → Linux development environment.
2. Open Linux Terminal and enter the project directory.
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
