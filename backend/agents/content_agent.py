class ContentAgent:
    def run(self, goal: str, research: dict, metrics: dict):
        opportunities = research.get("opportunities", [])
        risks = research.get("risks", [])

        content = f"""
PRODUCT POSITIONING:
AutoCorp AI helps businesses execute complex goals faster using autonomous planning, research, data analysis, content generation, and reporting agents.

GOAL:
{goal}

VALUE PROPOSITION:
Turn one business goal into a complete execution plan with research, insights, content, roadmap, and measurable KPIs.

TARGET USERS:
- Startup founders
- Business analysts
- Sales teams
- Marketing teams
- Operations managers
- Recruiters evaluating AI automation skills

MARKETING TAGLINE:
"From business goal to execution plan in minutes."

LINKEDIN POST:
Most AI tools only chat.
AutoCorp AI plans, researches, analyzes, generates, and executes structured business workflows.

It combines:
- Planner Agent
- Research Agent
- Data Agent
- Content Agent
- Executor Agent
- Memory System
- Report Generator

This is the future of business automation.

EMAIL CAMPAIGN:
Subject: Automate your business execution workflow with AutoCorp AI

Hi,

What if your team could convert a single business goal into a complete execution roadmap?

AutoCorp AI helps teams research markets, analyze KPIs, generate business content, identify risks, and create professional reports using a multi-agent AI workflow.

Best,
AutoCorp AI Team

KEY OPPORTUNITIES:
{chr(10).join(["- " + item for item in opportunities])}

KEY RISKS TO HANDLE:
{chr(10).join(["- " + item for item in risks])}

BUSINESS FEASIBILITY:
Estimated feasibility level: {metrics.get("feasibility")}
Estimated conversion rate: {metrics.get("conversion_rate")}%
Estimated revenue potential: ${metrics.get("total_revenue")}
"""

        return {
            "agent": "ContentAgent",
            "goal": goal,
            "content": content
        }
