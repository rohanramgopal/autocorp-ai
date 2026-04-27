from datetime import datetime
from backend.config import REPORT_DIR


class ReportTool:
    def generate_html_report(self, goal, plan, research, metrics, content, roadmap):
        created_at = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")

        task_rows = ""
        for task in plan:
            task_rows += f"""
            <tr>
                <td>{task['task_id']}</td>
                <td>{task['agent']}</td>
                <td>{task['task']}</td>
                <td>{task['priority']}</td>
            </tr>
            """

        competitors = "".join([f"<li>{x}</li>" for x in research["competitors"]])
        opportunities = "".join([f"<li>{x}</li>" for x in research["opportunities"]])
        risks = "".join([f"<li>{x}</li>" for x in research["risks"]])

        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>AutoCorp AI Report</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            background: #f4f7fb;
            padding: 30px;
            color: #111827;
        }}
        .container {{
            max-width: 1100px;
            margin: auto;
            background: white;
            padding: 35px;
            border-radius: 18px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.08);
        }}
        h1 {{
            color: #111827;
            font-size: 36px;
        }}
        h2 {{
            color: #2563eb;
            margin-top: 35px;
        }}
        .badge {{
            display: inline-block;
            padding: 8px 14px;
            background: #dbeafe;
            color: #1d4ed8;
            border-radius: 999px;
            margin: 5px;
            font-weight: bold;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 15px;
        }}
        th, td {{
            border: 1px solid #e5e7eb;
            padding: 12px;
            text-align: left;
        }}
        th {{
            background: #eff6ff;
        }}
        .metric {{
            background: #f9fafb;
            padding: 18px;
            border-radius: 14px;
            margin: 10px 0;
        }}
        pre {{
            background: #111827;
            color: #f9fafb;
            padding: 20px;
            border-radius: 12px;
            white-space: pre-wrap;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>AutoCorp AI Business Execution Report</h1>
        <p><strong>Generated:</strong> {created_at}</p>
        <p><strong>Goal:</strong> {goal}</p>

        <span class="badge">Multi-Agent AI</span>
        <span class="badge">Business Automation</span>
        <span class="badge">Execution Roadmap</span>

        <h2>Agent Plan</h2>
        <table>
            <tr>
                <th>ID</th>
                <th>Agent</th>
                <th>Task</th>
                <th>Priority</th>
            </tr>
            {task_rows}
        </table>

        <h2>Market Research</h2>
        <p>{research["market_summary"]}</p>

        <h3>Competitors</h3>
        <ul>{competitors}</ul>

        <h3>Opportunities</h3>
        <ul>{opportunities}</ul>

        <h3>Risks</h3>
        <ul>{risks}</ul>

        <h2>Business Metrics</h2>
        <div class="metric"><strong>Total Leads:</strong> {metrics["total_leads"]}</div>
        <div class="metric"><strong>Total Conversions:</strong> {metrics["total_conversions"]}</div>
        <div class="metric"><strong>Estimated Revenue:</strong> ${metrics["total_revenue"]}</div>
        <div class="metric"><strong>Conversion Rate:</strong> {metrics["conversion_rate"]}%</div>
        <div class="metric"><strong>Feasibility:</strong> {metrics["feasibility"]}</div>

        <h2>Generated Business Content</h2>
        <pre>{content}</pre>

        <h2>Execution Roadmap</h2>
        <pre>{roadmap}</pre>
    </div>
</body>
</html>
"""

        filename = f"autocorp_report_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.html"
        path = REPORT_DIR / filename

        with open(path, "w", encoding="utf-8") as file:
            file.write(html)

        return str(path)
