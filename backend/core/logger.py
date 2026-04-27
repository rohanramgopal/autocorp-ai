from datetime import datetime
from backend.config import LOG_DIR

LOG_FILE = LOG_DIR / "autocorp.log"


def log_event(event_type: str, message: str):
    timestamp = datetime.utcnow().isoformat()
    line = f"[{timestamp}] [{event_type.upper()}] {message}\\n"

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(line)

    return line
