# Case Risk Scoring API (FastAPI)

A lightweight backend API that calculates an explainable risk score for a case based on simple business rules.
Designed as a portfolio-ready example of building a validated, auditable decision service.

## Features
- `GET /health` health check endpoint
- `POST /risk-score` endpoint that returns:
  - `risk_score` (0–100 style additive score)
  - `risk_level` (Low/Medium/High)
  - `explanation` showing which rules contributed
- Input validation with clear 422 errors for invalid payloads

## Tech Stack
- Python
- FastAPI
- Uvicorn
- Pydantic (request validation)

## Quickstart

### 1) Create and activate a virtual environment
Windows (cmd):
```bat
python -m venv .venv
.venv\Scripts\activate.bat