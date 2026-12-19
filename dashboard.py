import json
import os
from datetime import datetime

import pandas as pd
import requests
import streamlit as st

try:
    API_URL = st.secrets["FACTORYMIND_API_URL"].rstrip("/")
except Exception:
    API_URL = os.getenv(
        "FACTORYMIND_API_URL",
        "http://127.0.0.1:8000"
    ).rstrip("/")
MACHINES = ["M-001", "M-002", "M-003"]

st.set_page_config(
    page_title="FactoryMind AI | Operations Center",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    .stApp { background: #08111f; color: #e8eef8; }
    [data-testid="stSidebar"] { background: #101c2d; border-right: 1px solid #24364d; }
    [data-testid="stMetric"] {
        background: linear-gradient(145deg, #14243a, #101b2c);
        border: 1px solid #29405d; padding: 15px; border-radius: 13px;
    }
    [data-testid="stMetricLabel"] { color: #9fb2ca; }
    [data-testid="stMetricValue"] { color: #f4f8ff; }
    div.stButton > button {
        border-radius: 9px; min-height: 42px; font-weight: 600;
        border: 1px solid #365477;
    }
    .hero {
        padding: 22px 24px; border-radius: 16px; margin-bottom: 18px;
        background: linear-gradient(110deg, #142943, #102033 65%, #182b40);
        border: 1px solid #294762;
    }
    .hero h1 { margin: 0; color: #f4f8ff; font-size: 2rem; }
    .hero p { color: #a9bdd4; margin: 7px 0 0 0; }
    .section-note { color: #91a7c0; font-size: .88rem; }
    .agent-card {
        background: #111f32; border: 1px solid #29405a; border-radius: 12px;
        padding: 14px; min-height: 150px;
    }
    .agent-card h4 { color: #eaf2ff; margin: 0 0 8px 0; font-size: 1rem; }
    .agent-card p { color: #aabbd0; font-size: .88rem; margin: 4px 0; }
    .twin {
        display: flex; align-items: center; justify-content: space-around;
        gap: 8px; padding: 20px 8px; background: #0d1a2b;
        border: 1px solid #29405a; border-radius: 14px; flex-wrap: wrap;
    }
    .machine {
        text-align: center; min-width: 130px; padding: 14px 10px;
        background: #14263c; border: 1px solid #35516e; border-radius: 12px;
    }
    .machine strong { display: block; color: #edf5ff; margin-top: 7px; }
    .machine small { color: #9bb0c7; }
    .machine .symbol { font-size: 1.8rem; }
    .arrow { color: #6d91b8; font-size: 1.5rem; }
    div[data-testid="stDataFrame"] { border: 1px solid #263b54; border-radius: 10px; }
</style>
""", unsafe_allow_html=True)


def api_get(path, **kwargs):
    response = requests.get(f"{API_URL}{path}", timeout=kwargs.pop("timeout", 6), **kwargs)
    response.raise_for_status()
    return response.json()


def api_post(path, payload):
    response = requests.post(f"{API_URL}{path}", json=payload, timeout=15)
    response.raise_for_status()
    return response.json()


def parse_event(row):
    """Convert a database event row into its stored workflow payload."""
    payload = row.get("payload", {})
    if isinstance(payload, str):
        try:
            payload = json.loads(payload)
        except json.JSONDecodeError:
            payload = {}
    return payload if isinstance(payload, dict) else {}


def safe_number(value, default=0.0):
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


# Header and connection status
st.markdown("""
<div class="hero">
  <h1>🏭 FactoryMind AI</h1>
  <p>Multi-agent factory intelligence · Predictive maintenance · Human-approved workflows</p>
</div>
""", unsafe_allow_html=True)

try:
    health = api_get("/health", timeout=3)
    backend_online = health.get("status") == "ok"
except requests.RequestException:
    backend_online = False

if not backend_online:
    st.error("Backend is not reachable. Start the API in a separate terminal:")
    st.code("python -m uvicorn app.main:app --reload --port 8000")
    st.stop()

with st.sidebar:
    st.header("Factory control room")
    machine_id = st.selectbox("Machine", MACHINES)
    scenario_label = st.selectbox("Simulation scenario", ["Abnormal", "Critical", "Normal"])
    st.caption("Sensor readings are simulated demonstration data.")
    run_button = st.button("▶ Run agent workflow", type="primary", use_container_width=True)
    st.divider()
    st.subheader("System status")
    st.success("API connected")
    st.caption(f"Endpoint: {API_URL}")
    st.caption("No real machinery is connected or controlled.")

if run_button:
    try:
        result = api_post("/simulate", {"scenario": scenario_label.lower(), "machine_id": machine_id})
        st.session_state["latest_event"] = result
        st.session_state["latest_event_id"] = result.get("orchestration", {}).get("event_id")
        st.toast("Agent workflow completed", icon="✅")
    except requests.RequestException as exc:
        st.error(f"Workflow request failed: {exc}")

# Fetch history and recover latest event after page refresh.
try:
    event_rows = api_get("/events?limit=100")
except (requests.RequestException, ValueError):
    event_rows = []

if not st.session_state.get("latest_event") and event_rows:
    latest_payload = parse_event(event_rows[0])
    if latest_payload:
        st.session_state["latest_event"] = latest_payload

latest = st.session_state.get("latest_event")
payloads = [parse_event(row) for row in event_rows]
payloads = [item for item in payloads if item]

st.subheader("Factory overview")
total_events = len(event_rows)
critical_events = sum(1 for row in event_rows if str(row.get("severity", "")).lower() == "critical")
pending_events = sum(1 for row in event_rows if row.get("workflow_status") == "awaiting_approval")
approved_events = sum(1 for row in event_rows if row.get("approved") == 1)

m1, m2, m3, m4 = st.columns(4)
m1.metric("Recorded events", total_events)
m2.metric("Critical alerts", critical_events)
m3.metric("Awaiting approval", pending_events)
m4.metric("Approved workflows", approved_events)

st.divider()

if latest:
    reading = latest.get("sensor_reading", {})
    monitoring = latest.get("monitoring", {})
    prediction = latest.get("prediction", {})
    decision = latest.get("decision", {})
    orchestration = latest.get("orchestration", {})

    st.subheader("Live machine snapshot")
    status = str(monitoring.get("status", "unknown")).upper()
    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("Machine", reading.get("machine_id", "—"))
    k2.metric("Temperature", f"{safe_number(reading.get('temperature')):.1f} °C")
    k3.metric("Vibration", f"{safe_number(reading.get('vibration')):.1f} mm/s")
    k4.metric("Production rate", f"{safe_number(reading.get('production_rate')):.1f}%")
    k5.metric("Maintenance risk", str(prediction.get("risk_level", "—")).upper())

    if status == "CRITICAL":
        st.error(f"🚨 CRITICAL — {monitoring.get('summary', '')}")
    elif status == "WARNING":
        st.warning(f"⚠️ WARNING — {monitoring.get('summary', '')}")
    else:
        st.success(f"✅ NORMAL — {monitoring.get('summary', '')}")

    st.subheader("Four-agent collaboration")
    agent_data = [
        ("01 · Monitoring Agent", "Sensor threshold analysis",
         "Status: " + status, "; ".join(monitoring.get("alerts", [])) or "No abnormality detected."),
        ("02 · Predictive Intelligence", "Maintenance risk estimation",
         "Risk: " + str(prediction.get("risk_level", "unknown")).upper(),
         prediction.get("maintenance_recommendation", "No recommendation available.")),
        ("03 · Decision-Making Agent", "Rule-based action recommendation",
         "Priority: " + str(decision.get("priority", "unknown")).upper(),
         decision.get("recommended_action", "No action available.")),
        ("04 · Execution & Orchestration", "Workflow coordination and approval gate",
         "Workflow: " + str(orchestration.get("workflow_status", "unknown")).replace("_", " ").upper(),
         orchestration.get("execution_message", "")),
    ]
    cols = st.columns(4)
    for col, (name, subtitle, headline, detail) in zip(cols, agent_data):
        with col:
            st.markdown(
                f'<div class="agent-card"><h4>{name}</h4><p>{subtitle}</p>'
                f'<p><b>{headline}</b></p><p>{detail}</p></div>',
                unsafe_allow_html=True,
            )

    if orchestration.get("human_approval_required") and orchestration.get("workflow_status") == "awaiting_approval":
        st.subheader("Human approval gate")
        st.info("A supervisor must review this recommendation. This prototype records approval only; it does not operate machinery.")
        left, right = st.columns(2)
        event_id = orchestration.get("event_id")
        with left:
            if st.button("Approve recommendation", type="primary", use_container_width=True):
                try:
                    updated = api_post(
                        f"/events/{event_id}/approval",
                        {"approved": True, "reviewer": "Factory Supervisor"},
                    )
                    st.session_state["latest_event"] = updated
                    st.rerun()
                except requests.RequestException as exc:
                    st.error(f"Approval could not be saved: {exc}")
        with right:
            if st.button("Reject recommendation", use_container_width=True):
                try:
                    updated = api_post(
                        f"/events/{event_id}/approval",
                        {"approved": False, "reviewer": "Factory Supervisor"},
                    )
                    st.session_state["latest_event"] = updated
                    st.rerun()
                except requests.RequestException as exc:
                    st.error(f"Rejection could not be saved: {exc}")
    elif orchestration.get("workflow_status") == "approved_for_manual_execution":
        st.success("Supervisor approval recorded. Manual execution remains outside this prototype.")
    elif orchestration.get("workflow_status") == "rejected_by_reviewer":
        st.warning("Supervisor rejected the recommendation. No action was executed.")

    with st.expander("View complete workflow payload (JSON)"):
        st.json(latest)
else:
    st.info("Choose a machine and scenario in the sidebar, then run the agent workflow.")

st.divider()
st.subheader("Factory digital twin · conceptual view")
st.markdown("""
<div class="twin">
  <div class="machine"><span class="symbol">📡</span><strong>Sensor layer</strong><small>Temperature · Vibration</small></div>
  <span class="arrow">→</span>
  <div class="machine"><span class="symbol">⚙️</span><strong>Machine M-001</strong><small>Illustrative asset</small></div>
  <span class="arrow">→</span>
  <div class="machine"><span class="symbol">🤖</span><strong>AI agents</strong><small>Analyze · Predict · Decide</small></div>
  <span class="arrow">→</span>
  <div class="machine"><span class="symbol">🧑‍💼</span><strong>Supervisor</strong><small>Human approval gate</small></div>
</div>
""", unsafe_allow_html=True)
st.caption("Conceptual digital-twin workflow only. No live Omniverse scene or physical equipment connection is included.")

st.divider()
st.subheader("Sensor trends")
if payloads:
    trend_rows = []
    for item in reversed(payloads):
        sensor = item.get("sensor_reading", {})
        trend_rows.append({
            "Event": item.get("orchestration", {}).get("event_id", "")[:8],
            "Temperature (°C)": safe_number(sensor.get("temperature")),
            "Vibration (mm/s)": safe_number(sensor.get("vibration")),
            "Production rate (%)": safe_number(sensor.get("production_rate")),
        })
    trend = pd.DataFrame(trend_rows)
    t1, t2, t3 = st.columns(3)
    with t1:
        st.markdown("**Temperature**")
        st.line_chart(trend.set_index("Event")[["Temperature (°C)"]], height=190)
    with t2:
        st.markdown("**Vibration**")
        st.line_chart(trend.set_index("Event")[["Vibration (mm/s)"]], height=190)
    with t3:
        st.markdown("**Production rate**")
        st.line_chart(trend.set_index("Event")[["Production rate (%)"]], height=190)
else:
    st.caption("Run a simulation to populate sensor trend charts.")

st.subheader("Event history")
if event_rows:
    display_rows = []
    for row in event_rows:
        display_rows.append({
            "Event ID": str(row.get("event_id", ""))[:8],
            "Machine": row.get("machine_id", ""),
            "Severity": str(row.get("severity", "")).upper(),
            "Workflow": str(row.get("workflow_status", "")).replace("_", " "),
            "Approval": ("Approved" if row.get("approved") == 1 else
                         "Rejected" if row.get("approved") == 0 else "Pending / N/A"),
            "Created": row.get("created_at", ""),
        })
    history_df = pd.DataFrame(display_rows)
    st.dataframe(history_df, use_container_width=True, hide_index=True)
    st.download_button(
        "⬇ Download event history (CSV)",
        data=history_df.to_csv(index=False).encode("utf-8"),
        file_name="factorymind_event_history.csv",
        mime="text/csv",
    )
else:
    st.caption("No events have been recorded yet.")

st.divider()
with st.expander("NVIDIA technology integration roadmap"):
    st.markdown("""
    | Technology | Intended role in a future implementation |
    |---|---|
    | NVIDIA NIM | Deploy and serve selected inference models |
    | NVIDIA NeMo | Support agent lifecycle, evaluation and guardrails |
    | NVIDIA Nemotron | Reasoning model option for agent decisions |
    | Embeddings + RAG | Retrieve equipment manuals and maintenance history |
    | Omniverse + OpenUSD | Build and synchronize a factory digital-twin scene |
    | Isaac Sim | Optional robotics and physical-system simulation |

    **Implementation status:** This submitted prototype currently uses simulated sensor readings,
    Python rule-based agents, FastAPI and SQLite. The NVIDIA services listed above are a proposed
    integration mapping, not active connections in this codebase.
    """)

st.caption("FactoryMind AI · Educational smart-factory orchestration prototype · Human review required for operational interventions.")
