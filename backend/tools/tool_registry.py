from backend.tools.web_tool import WebTool
from backend.tools.data_tool import DataTool


class ToolRegistry:
    def __init__(self):
        self.web_tool = WebTool()
        self.data_tool = DataTool()

    def run_tool(self, tool_name: str, goal: str):
        if tool_name == "market_research":
            return self.web_tool.search_market(goal)

        if tool_name == "business_metrics":
            df = self.data_tool.generate_business_metrics(goal)
            metrics = self.data_tool.calculate_scores(df)
            return {
                "data": df.to_dict(orient="records"),
                "metrics": metrics
            }

        if tool_name == "segments":
            return self.data_tool.generate_customer_segments()

        if tool_name == "risk_matrix":
            return self.data_tool.generate_risk_matrix()

        return {
            "error": f"Unknown tool: {tool_name}"
        }

    def available_tools(self):
        return [
            {
                "name": "market_research",
                "description": "Research competitors, opportunities, market summary, and risks."
            },
            {
                "name": "business_metrics",
                "description": "Generate revenue, leads, conversions, churn, CAC, and LTV analytics."
            },
            {
                "name": "segments",
                "description": "Generate customer segments and pain points."
            },
            {
                "name": "risk_matrix",
                "description": "Generate probability-impact risk matrix."
            }
        ]
