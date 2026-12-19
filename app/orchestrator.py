from app.agents.decision_agent import DecisionMakingAgent
from app.agents.monitoring_agent import MonitoringAgent
from app.agents.orchestration_agent import ExecutionOrchestrationAgent
from app.agents.predictive_agent import PredictiveIntelligenceAgent
from app.schemas import SensorReading
from app.services.database import save_event


class FactoryOrchestrator:
    """Runs the four specialist agents in a defined sequence."""

    def __init__(self):
        self.monitor = MonitoringAgent()
        self.predictor = PredictiveIntelligenceAgent()
        self.decision_maker = DecisionMakingAgent()
        self.orchestrator = ExecutionOrchestrationAgent()

    def process(self, reading: SensorReading) -> dict:
        monitoring = self.monitor.run(reading)
        prediction = self.predictor.run(monitoring)
        decision = self.decision_maker.run(monitoring, prediction)
        orchestration = self.orchestrator.run(monitoring, prediction, decision)
        result = {
            "sensor_reading": reading.model_dump(mode="json"),
            "monitoring": monitoring,
            "prediction": prediction,
            "decision": decision,
            "orchestration": orchestration,
            "approval": None,
        }
        save_event(result)
        return result
