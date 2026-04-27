from backend.tools.web_tool import WebTool


class ResearchAgent:
    def __init__(self):
        self.web_tool = WebTool()

    def run(self, goal: str):
        research = self.web_tool.search_market(goal)

        summary = {
            "agent": "ResearchAgent",
            "goal": goal,
            "output": research
        }

        return summary
