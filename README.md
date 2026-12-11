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

## Run on ChromeOS
1. Enable Settings → Advanced → Developers → Linux development environment.
2. Open Linux Terminal and enter the extracted project directory.
3. Run:
   `python3 -m venv .venv`
   `source .venv/bin/activate`
   `python -m pip install -r requirements.txt`
   `python -m uvicorn main:app --host 0.0.0.0 --port 8000`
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
