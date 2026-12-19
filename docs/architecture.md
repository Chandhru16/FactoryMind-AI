# FactoryMind AI — Architecture

## Purpose

FactoryMind AI is an educational smart-factory prototype. Simulated machine readings
are processed by four collaborating Python agents. The system produces maintenance
insights and records supervisor approval decisions. It does not connect to or control
physical machinery.

## Architecture

```mermaid
flowchart TD
    A[Simulated Sensor Reading] --> B[Monitoring Agent]
    B --> C[Predictive Intelligence Agent]
    C --> D[Decision-Making Agent]
    D --> E[Execution & Orchestration Agent]
    E --> F{Human approval required?}
    F -->|Yes| G[Supervisor review]
    F -->|No| H[Workflow completed]
    G --> I[Approval or rejection recorded]
    H --> J[(SQLite Event History)]
    I --> J
    J --> K[Streamlit Operations Dashboard]
```

## Agent responsibilities

1. **Monitoring Agent** — compares temperature, vibration and production-rate values
   with configurable demonstration thresholds.
2. **Predictive Intelligence Agent** — assigns a heuristic maintenance-risk level
   and lists possible causes. It is not a trained predictive-maintenance model.
3. **Decision-Making Agent** — maps status and risk to a reviewable recommendation.
4. **Execution & Orchestration Agent** — coordinates outputs and marks workflows
   as completed or awaiting human approval.

## Technology stack

- Python and Pydantic for typed sensor and request data.
- FastAPI for simulation, analysis, event-history and approval endpoints.
- Streamlit for the interactive operations dashboard.
- SQLite for event and approval history.

## NVIDIA integration roadmap

| Technology | Planned purpose |
|---|---|
| NVIDIA NIM | Model inference serving |
| NVIDIA NeMo | Agent evaluation, lifecycle and guardrails |
| NVIDIA Nemotron | Reasoning model option |
| Embeddings and RAG | Retrieval of manuals and maintenance history |
| Omniverse and OpenUSD | Factory digital-twin scene |
| Isaac Sim | Optional robotics simulation |

These are proposed integration points only. They are not live integrations in this
prototype.
