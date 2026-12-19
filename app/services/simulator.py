import random

from app.schemas import SensorReading


def generate_reading(scenario: str, machine_id: str) -> SensorReading:
    """Generate illustrative sensor data; values are not from real equipment."""
    if scenario == "normal":
        values = (random.uniform(40, 65), random.uniform(2, 5), random.uniform(75, 98))
    elif scenario == "critical":
        values = (random.uniform(92, 105), random.uniform(10.5, 14), random.uniform(15, 35))
    else:
        values = (random.uniform(78, 89), random.uniform(7.2, 9.5), random.uniform(40, 70))

    return SensorReading(
        machine_id=machine_id,
        temperature=round(values[0], 1),
        vibration=round(values[1], 1),
        production_rate=round(values[2], 1),
    )
