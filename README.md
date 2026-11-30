# FleetGuard Enterprise – Predictive Maintenance Prototype

A modular Streamlit portfolio prototype featuring failure-risk prediction, SHAP explanations,
live telemetry simulation, anomaly flags, maintenance ROI estimation, an optional LLM copilot,
SQLite/PostgreSQL storage configuration, and PDF vehicle reports.

## Important data limitation
The included 100,000-row dataset is **synthetic**. It is suitable for software demonstration and
pipeline practice, not evidence of real-world model performance. The current dataset has no
genuine time-to-failure labels, so a validated Remaining Useful Life (RUL) model is not included.
Do not present the demo's risk probability as a calibrated real-world probability.

## Setup (Windows / VS Code)
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m src.ml.train
python -m streamlit run app.py
```

## Features
- Executive Overview: fleet KPIs, risk mix, priority list.
- Predict & Explain: XGBoost prediction and SHAP feature contribution chart.
- Live Monitoring: synthetic sensor stream, threshold-based anomaly flags, downloadable alert log.
- Cost & ROI Optimizer: configurable assumptions for preventive-vs-breakdown costs.
- AI Maintenance Copilot: deterministic fleet Q&A; optional OpenAI API integration using `.env`.
- Reports & Admin: PDF health report, demo roles, database status.

## Database
SQLite is used by default. For PostgreSQL, set `DATABASE_URL` in `.env`, e.g.
`postgresql+psycopg://username:password@localhost:5432/fleetguard`
and install `psycopg[binary]`. The included database module persists alert events.

## Model and SHAP
The training script excludes `Failure_Probability`, `Risk_Level`, and `Failure_Type` from features
to prevent target leakage. Model files are generated locally and excluded from Git.

## Production hardening still required
Before real deployment: real fleet telemetry and verified labels, chronological validation,
calibration, security-reviewed authentication/authorization, secrets management, alert retries,
observability, backups, load tests, and safety review by qualified maintenance personnel.
