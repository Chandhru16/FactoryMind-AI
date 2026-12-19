# FactoryMind AI — Professional Smart Factory Prototype

FactoryMind AI demonstrates a multi-agent workflow for simulated smart-factory
monitoring and maintenance recommendations.

## Features

- Four collaborating agents: Monitoring, Predictive Intelligence, Decision-Making,
  and Execution & Orchestration.
- Normal, abnormal and critical sensor scenarios.
- Human approval and rejection workflow for interventions.
- FastAPI backend and SQLite event history.
- Streamlit operations dashboard with KPI cards, sensor trend charts, event history
  and CSV export.
- Conceptual digital-twin workflow view.
- Clear NVIDIA technology integration roadmap.

> **Safety and scope:** Sensor values are simulated. The application does not connect
> to or control real machines. Maintenance risk is heuristic and is not a validated
> failure prediction. Supervisor approval is recorded for demonstration purposes.

## Requirements

- Python 3.12 recommended.
- Windows, macOS or Linux.
- VS Code (recommended).

## Setup on Windows PowerShell

Open a terminal in the project folder:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, use:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Run the application

**Terminal 1 — FastAPI backend:**

```powershell
python -m uvicorn app.main:app --reload --port 8000
```

API health: http://127.0.0.1:8000/health  
Interactive API documentation: http://127.0.0.1:8000/docs

**Terminal 2 — Streamlit dashboard:**

```powershell
python -m streamlit run dashboard.py
```

The dashboard normally opens at http://localhost:8501.

## Demo flow

1. Select a machine and choose **Normal**, **Abnormal** or **Critical**.
2. Click **Run agent workflow**.
3. Review the sensor snapshot and four agent outputs.
4. For warning or critical scenarios, approve or reject the recommendation.
5. Review the event history and download it as CSV.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | API health |
| POST | `/simulate` | Generate simulated sensor values and run agents |
| POST | `/analyze` | Analyze supplied sensor values |
| GET | `/events?limit=100` | Retrieve event history |
| POST | `/events/{event_id}/approval` | Record approval or rejection |

## Tests

```powershell
python -m pytest -q
```

## Project structure

```text
factorymind-ai/
├── app/
│   ├── agents/
│   ├── services/
│   ├── config.py
│   ├── main.py
│   ├── orchestrator.py
│   └── schemas.py
├── docs/
│   └── architecture.md
├── tests/
│   └── test_agents.py
├── dashboard.py
├── requirements.txt
└── README.md
```

## NVIDIA technology mapping

The architecture document explains potential use of NVIDIA NIM, NeMo, Nemotron,
Embeddings/RAG, Omniverse/OpenUSD and Isaac Sim. These are roadmap mappings, not
active service integrations in this prototype.

## Suggested demo narration

"FactoryMind AI receives simulated sensor readings. The Monitoring Agent detects
abnormal values. The Predictive Intelligence Agent estimates maintenance risk using
transparent rules. The Decision-Making Agent prepares an action recommendation.
Finally, the Execution and Orchestration Agent coordinates the workflow and waits
for supervisor approval when needed. All events are saved to SQLite and displayed
in the dashboard. This is a safe prototype and does not control real machinery."
