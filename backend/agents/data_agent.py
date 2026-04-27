from backend.tools.data_tool import DataTool


class DataAgent:
    def __init__(self):
        self.data_tool = DataTool()

    def run(self, goal: str):
        df = self.data_tool.generate_business_metrics(goal)
        scores = self.data_tool.calculate_scores(df)
        segments = self.data_tool.generate_customer_segments()
        tasks = self.data_tool.generate_tasks()
        risks = self.data_tool.generate_risk_matrix()

        return {
            "agent": "DataAgent",
            "goal": goal,
            "data": df.to_dict(orient="records"),
            "metrics": scores,
            "segments": segments,
            "tasks": tasks,
            "risks": risks
        }
