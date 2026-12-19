import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = os.getenv("FACTORYMIND_DATABASE_PATH", str(BASE_DIR / "factorymind.db"))

TEMPERATURE_WARNING = float(os.getenv("TEMPERATURE_WARNING", "75"))
TEMPERATURE_CRITICAL = float(os.getenv("TEMPERATURE_CRITICAL", "90"))
VIBRATION_WARNING = float(os.getenv("VIBRATION_WARNING", "7"))
VIBRATION_CRITICAL = float(os.getenv("VIBRATION_CRITICAL", "10"))
