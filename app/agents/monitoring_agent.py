from app.config import (
    TEMPERATURE_CRITICAL,
    TEMPERATURE_WARNING,
    VIBRATION_CRITICAL,
    VIBRATION_WARNING,
)
from app.schemas import SensorReading


class MonitoringAgent:
    """Checks incoming sensor values against configurable demo thresholds."""

    name = "Monitoring Agent"

    def run(self, reading: SensorReading) -> dict:
        alerts: list[str] = []
        severity = "normal"

        if reading.temperature >= TEMPERATURE_CRITICAL:
            alerts.append(f"Critical temperature: {reading.temperature:.1f} °C")
            severity = "critical"
        elif reading.temperature >= TEMPERATURE_WARNING:
            alerts.append(f"Temperature above warning threshold: {reading.temperature:.1f} °C")
            severity = "warning"

        if reading.vibration >= VIBRATION_CRITICAL:
            alerts.append(f"Critical vibration: {reading.vibration:.1f} mm/s")
            severity = "critical"
        elif reading.vibration >= VIBRATION_WARNING:
            alerts.append(f"Vibration above warning threshold: {reading.vibration:.1f} mm/s")
            if severity != "critical":
                severity = "warning"

        if reading.production_rate < 40:
            alerts.append(f"Production rate is low: {reading.production_rate:.1f}%")
            if severity == "normal":
                severity = "warning"

        return {
            "agent": self.name,
            "machine_id": reading.machine_id,
            "status": severity,
            "abnormal": severity != "normal",
            "alerts": alerts,
            "sensor_snapshot": reading.model_dump(mode="json"),
            "summary": (
                "Abnormal operating condition detected."
                if alerts else "Machine operating within demo thresholds."
            ),
        }
