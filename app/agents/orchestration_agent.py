from uuid import uuid4


class ExecutionOrchestrationAgent:
    """Coordinates agent outputs and gates intervention workflows behind approval."""

    name = "Execution & Orchestration Agent"

    def run(self, monitoring_result: dict, prediction_result: dict, decision_result: dict) -> dict:
        event_id = str(uuid4())
        needs_approval = bool(decision_result["approval_required"])
        return {
            "agent": self.name,
            "event_id": event_id,
            "workflow_status": "awaiting_approval" if needs_approval else "completed",
            "human_approval_required": needs_approval,
            "execution_message": (
                "Recommendation prepared; waiting for human approval."
                if needs_approval else
                "No intervention required. Monitoring workflow completed."
            ),
            "agent_sequence": [
                monitoring_result["agent"],
                prediction_result["agent"],
                decision_result["agent"],
                self.name,
            ],
        }
