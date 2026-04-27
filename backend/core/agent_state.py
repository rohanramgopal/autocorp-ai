from datetime import datetime


class AgentTimeline:
    def __init__(self):
        self.events = []

    def add(self, agent: str, action: str, status: str, detail: str):
        self.events.append({
            "timestamp": datetime.utcnow().isoformat(),
            "agent": agent,
            "action": action,
            "status": status,
            "detail": detail
        })

    def all(self):
        return self.events
