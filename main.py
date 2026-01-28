from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class CaseInput(BaseModel):
    days_open: int = Field(...,ge=0, le=365)
    priority: int = Field(...,ge=1, le=5)
    escalated: bool

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/risk-score")
def risk_score(case: CaseInput):
    score = 0 

    # Business rules
    if case.days_open > 30:
        score += 40
    if case.priority >= 4:
        score += 30
    if case.escalated:
        score += 30
    
    if score >= 70:
        level = "High"
    elif score >= 40:
        level = "Medium"
    else:
        level = "low"

    return {
        "risk_score": score,
        "risk_level": level,
        "explanation":{
            "days_open_rule": "Over 30 days" if case.days_open > 30 else "Within range",
            "priority_rule": f"Priority {case.priority}",
            "escalation_rule": "Escalated" if case.escalated else "Not escalated"
        },
    }




