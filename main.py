from pathlib import Path
import csv
from typing import Literal
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "sample_population.csv"
app = FastAPI(title="SmileCheck API", description="Educational oral-health assessment and synthetic population dashboard.")
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")

class AssessmentInput(BaseModel):
    age_group: Literal["6 months to 6 years", "6 years to 12 years", "12 to 18 years", "18-24", "25-34", "35-44", "45-54", "55+"]
    brushing: Literal["twice_or_more", "once", "less_than_once"]
    sugar: Literal["low", "moderate", "high"]
    dental_visit: Literal["within_6_months", "6_to_12_months", "over_12_months", "never"]
    gum_bleeding: bool
    tooth_pain: bool

def classify_answers(data: AssessmentInput):
    score, suggestions = 0, []
    score += {"twice_or_more": 0, "once": 1, "less_than_once": 2}[data.brushing]
    if data.brushing != "twice_or_more":
        suggestions.append("Consider brushing twice daily with fluoride toothpaste.")
    score += {"low": 0, "moderate": 1, "high": 2}[data.sugar]
    if data.sugar == "high":
        suggestions.append("Frequent sugary food or drink intake can increase the risk of tooth decay.")
    score += {"within_6_months": 0, "6_to_12_months": 1, "over_12_months": 2, "never": 2}[data.dental_visit]
    if data.dental_visit in ("over_12_months", "never"):
        suggestions.append("Consider arranging a dental check-up, even if you have no symptoms.")
    if data.gum_bleeding:
        score += 2
        suggestions.append("Bleeding gums should be discussed with a dental professional.")
    if data.tooth_pain:
        score += 3
        suggestions.append("Tooth pain needs assessment by a dental professional.")
    if score <= 2:
        category, message = "Lower", "Your answers indicate fewer of the selected self-reported risk factors."
    elif score <= 5:
        category, message = "Moderate", "Your answers indicate some oral-health habits or symptoms worth reviewing."
    else:
        category, message = "Higher", "Your answers indicate several factors that deserve attention."
    if not suggestions:
        suggestions.append("Keep up your current preventive habits and attend routine dental check-ups.")
    return {"category": category, "score": score, "message": message, "suggestions": suggestions,
            "disclaimer": "Educational self-assessment using simple rules, not a diagnosis or validated clinical risk prediction. It cannot replace advice from a dentist."}

@app.get("/")
def home():
    return FileResponse(ROOT / "static" / "index.html")

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "SmileCheck API"}

@app.post("/api/assess")
def assess(data: AssessmentInput):
    return classify_answers(data)

@app.get("/api/stats")
def stats():
    with DATA_FILE.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    total = len(rows)
    def pct(n):
        return round(n / total * 100, 1) if total else 0
    caries = sum(r["reported_caries"] == "yes" for r in rows)
    gum = sum(r["gum_bleeding"] == "yes" for r in rows)
    recent = sum(r["dental_visit"] == "within_6_months" for r in rows)
    age_data = []
    for group in ["6 months to 6 years", "6 years to 12 years", "12 to 18 years", "18-24", "25-34", "35-44", "45-54", "55+"]:
        subset = [r for r in rows if r["age_group"] == group]
        affected = sum(r["reported_caries"] == "yes" for r in subset)
        age_data.append({"age_group": group, "caries_percent": round(affected / len(subset) * 100, 1) if subset else 0, "sample_size": len(subset)})
    sugar_data = []
    for group in ["low", "moderate", "high"]:
        subset = [r for r in rows if r["sugar"] == group]
        affected = sum(r["reported_caries"] == "yes" for r in subset)
        sugar_data.append({"sugar": group.title(), "caries_percent": round(affected / len(subset) * 100, 1) if subset else 0, "sample_size": len(subset)})
    return {"dataset_label": "SIMULATED DATA — not representative of a real population", "total_records": total,
            "reported_caries_percent": pct(caries), "gum_bleeding_percent": pct(gum),
            "recent_dental_visit_percent": pct(recent), "caries_by_age": age_data, "caries_by_sugar": sugar_data}
