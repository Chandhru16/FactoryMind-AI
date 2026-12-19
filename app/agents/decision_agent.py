class DecisionMakingAgent:
    """Maps monitoring and prediction outputs to safe, reviewable recommendations."""

    name = "Decision-Making Agent"

    def run(self, monitoring_result: dict, prediction_result: dict) -> dict:
        status = monitoring_result["status"]
        if status == "critical":
            action = "Request supervisor approval for a controlled machine stop and immediate inspection."
            approval_required = True
            priority = "critical"
        elif status == "warning":
            action = "Notify the supervisor and schedule a maintenance inspection; continue close monitoring."
            approval_required = True
            priority = "high"
        else:
            action = "Continue normal operation and routine monitoring."
            approval_required = False
            priority = "normal"

        return {
            "agent": self.name,
            "priority": priority,
            "recommended_action": action,
            "approval_required": approval_required,
            "reasoning": (
                f"Monitoring status is '{status}' and predicted maintenance risk is "
                f"'{prediction_result['risk_level']}'."
            ),
            "safety_note": (
                "This prototype never directly controls real machinery. "
                "Human review is required for operational interventions."
            ),
        }
