import json
from backend.core.llm import OllamaLLM


class PlannerAgent:
    def __init__(self):
        self.llm = OllamaLLM()

    def create_plan(self, goal: str):
        if self.llm.available():
            prompt = f"""
You are an elite AI project planner.

Create a multi-agent execution plan for this business goal:
{goal}

Return ONLY valid JSON list.
Each item must have:
task_id, agent, task, priority, tool_needed

Use agents:
ResearchAgent, DataAgent, ContentAgent, ExecutorAgent, VerifierAgent

Example:
[
  {{
    "task_id": 1,
    "agent": "ResearchAgent",
    "task": "Analyze market and competitors",
    "priority": "High",
    "tool_needed": "market_research"
  }}
]
"""
            response = self.llm.generate(prompt, temperature=0.2)

            try:
                plan = json.loads(response)
                if isinstance(plan, list):
                    return plan
            except Exception:
                pass

        return [
            {
                "task_id": 1,
                "agent": "ResearchAgent",
                "task": f"Research market context, competitors, risks, and opportunities for: {goal}",
                "priority": "High",
                "tool_needed": "market_research"
            },
            {
                "task_id": 2,
                "agent": "DataAgent",
                "task": f"Analyze business feasibility, customer segments, revenue potential, and KPIs for: {goal}",
                "priority": "High",
                "tool_needed": "business_metrics"
            },
            {
                "task_id": 3,
                "agent": "ContentAgent",
                "task": f"Generate marketing copy, positioning, launch messaging, and outreach material for: {goal}",
                "priority": "Medium",
                "tool_needed": "segments"
            },
            {
                "task_id": 4,
                "agent": "ExecutorAgent",
                "task": f"Create final execution roadmap and report for: {goal}",
                "priority": "High",
                "tool_needed": "risk_matrix"
            },
            {
                "task_id": 5,
                "agent": "VerifierAgent",
                "task": "Verify final output quality, risk, and completeness",
                "priority": "High",
                "tool_needed": "verification"
            }
        ]
