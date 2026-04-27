class WebTool:
    def search_market(self, goal: str):
        return {
            "market_summary": (
                f"The market related to '{goal}' shows demand for automation, "
                "AI-driven productivity, faster decision-making, and reduced manual operations."
            ),
            "competitors": [
                "Generic AI assistants",
                "CRM automation platforms",
                "Workflow automation tools",
                "Enterprise copilots"
            ],
            "opportunities": [
                "Automate repetitive business tasks",
                "Provide decision-ready reports",
                "Integrate multiple business tools",
                "Reduce manual research and planning time"
            ],
            "risks": [
                "Low trust in autonomous decisions",
                "Data privacy concerns",
                "Integration complexity",
                "Hallucinated outputs if not validated"
            ]
        }
