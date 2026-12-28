# Advisor AI Agent Workflow with Human Review

Synthetic-data learning project built for interview preparation. Industry-style pipeline with validation, KPI computation, forecasting, anomaly detection and drift monitoring. No production or employer data is used.

## Architecture
```mermaid
flowchart LR
 A[Synthetic source] --> B[Validation gate] --> C[KPI computation] --> D[Forecast and anomalies] --> E[Drift monitoring] --> F[Reporting]
```

## What it does
- Designed agent steps for research summary, risk check and human approval.
- Logged tool calls, escalations and final decisions for auditability.
- Monitored completion rate and failure modes across synthetic cases.

## Technologies
Python, LangChain, LangGraph, Docker

## Run
```bash
python3 main.py
python3 -m unittest test_main.py
```
