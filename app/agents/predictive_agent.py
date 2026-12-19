class PredictiveIntelligenceAgent:
    """Produces transparent, rule-based maintenance insights for the prototype."""

    name = "Predictive Intelligence Agent"

    def run(self, monitoring_result: dict) -> dict:
        snapshot = monitoring_result["sensor_snapshot"]
        temperature = float(snapshot["temperature"])
        vibration = float(snapshot["vibration"])
        severity = monitoring_result["status"]

        risks = []
        if temperature >= 75:
            risks.append("Thermal stress may accelerate component wear.")
        if vibration >= 7:
            risks.append("Elevated vibration may indicate imbalance or bearing wear.")
        if not risks:
            risks.append("No immediate maintenance risk indicated by this single reading.")

        if severity == "critical":
            risk_level, maintenance_window = "high", "Immediate supervisor review"
        elif severity == "warning":
            risk_level, maintenance_window = "medium", "Inspect during the next planned maintenance window"
        else:
            risk_level, maintenance_window = "low", "Continue routine monitoring"

        return {
            "agent": self.name,
            "risk_level": risk_level,
            "possible_causes": risks,
            "maintenance_recommendation": maintenance_window,
            "confidence_note": (
                "Heuristic prototype estimate based on one simulated sensor snapshot; "
                "not a validated failure prediction."
            ),
        }
