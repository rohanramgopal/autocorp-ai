import json
from backend.core.llm import OllamaLLM
from backend.tools.tool_registry import ToolRegistry


class AutonomousAgent:
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role
        self.llm = OllamaLLM()
        self.tools = ToolRegistry()

    def think(self, goal: str, memory_context: str):
        prompt = f"""
You are {self.name}.
Role: {self.role}

Goal:
{goal}

Relevant memory:
{memory_context}

Available tools:
{json.dumps(self.tools.available_tools(), indent=2)}

Choose the best tools needed and create an execution plan.

Return ONLY valid JSON in this format:
{{
  "reasoning": "short reasoning",
  "tools": ["market_research", "business_metrics"],
  "expected_output": "what you will produce"
}}
"""
        response = self.llm.generate(prompt)

        try:
            return json.loads(response)
        except Exception:
            return {
                "reasoning": response,
                "tools": ["market_research", "business_metrics"],
                "expected_output": "Fallback execution plan"
            }

    def act(self, goal: str, selected_tools: list):
        outputs = {}

        for tool in selected_tools:
            outputs[tool] = self.tools.run_tool(tool, goal)

        return outputs

    def respond(self, goal: str, tool_outputs: dict):
        prompt = f"""
You are {self.name}, an expert {self.role}.

Business goal:
{goal}

Tool outputs:
{json.dumps(tool_outputs, indent=2)}

Create a professional, detailed, recruiter-grade output.
Include:
- insights
- decisions
- action recommendations
- risks
- next steps

Do not mention that data is simulated.
"""
        return self.llm.generate(prompt, temperature=0.4)
