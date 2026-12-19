from app.agents.decision_agent import DecisionMakingAgent
from app.agents.monitoring_agent import MonitoringAgent
from app.agents.predictive_agent import PredictiveIntelligenceAgent
from app.schemas import SensorReading


def test_normal_reading_has_low_risk_and_no_approval():
    reading = SensorReading(
        machine_id="M-001",
        temperature=50,
        vibration=3,
        production_rate=90,
    )
    monitoring = MonitoringAgent().run(reading)
    prediction = PredictiveIntelligenceAgent().run(monitoring)
    decision = DecisionMakingAgent().run(monitoring, prediction)

    assert monitoring["status"] == "normal"
    assert prediction["risk_level"] == "low"
    assert decision["approval_required"] is False


def test_critical_reading_requires_human_approval():
    reading = SensorReading(
        machine_id="M-002",
        temperature=98,
        vibration=12,
        production_rate=25,
    )
    monitoring = MonitoringAgent().run(reading)
    prediction = PredictiveIntelligenceAgent().run(monitoring)
    decision = DecisionMakingAgent().run(monitoring, prediction)

    assert monitoring["status"] == "critical"
    assert prediction["risk_level"] == "high"
    assert decision["approval_required"] is True
