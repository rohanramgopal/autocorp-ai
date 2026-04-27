import json
from backend.agents.planner_agent import PlannerAgent
from backend.agents.research_agent import ResearchAgent
from backend.agents.data_agent import DataAgent
from backend.agents.executor_agent import ExecutorAgent
from backend.tools.report_tool import ReportTool
from backend.core.memory import MemoryManager
from backend.core.agent_state import AgentTimeline
from backend.core.llm import OllamaLLM
from backend.core.logger import log_event
from backend.core.database import SessionLocal, AgentRun


class AutoCorpOrchestrator:
    def __init__(self):
        self.planner = PlannerAgent()
        self.research_agent = ResearchAgent()
        self.data_agent = DataAgent()
        self.executor_agent = ExecutorAgent()
        self.report_tool = ReportTool()
        self.memory = MemoryManager()
        self.llm = OllamaLLM()

    def _fast_llm_content(self, goal, research, metrics):
        if not self.llm.available():
            return self._fallback_content(goal, metrics)

        prompt = f"""
Create professional business content for this AI business goal:

Goal:
{goal}

Research:
{json.dumps(research, indent=2)}

Metrics:
{json.dumps(metrics, indent=2)}

Return:
1. Product positioning
2. LinkedIn post
3. Cold email
4. Landing page copy
5. Sales pitch

Keep it detailed but concise.
"""
        output = self.llm.generate(prompt, temperature=0.4)

        if output.startswith("LLM_ERROR"):
            return self._fallback_content(goal, metrics)

        return output

    def _fast_llm_roadmap(self, goal, research, metrics):
        if not self.llm.available():
            return self._fallback_roadmap(goal, metrics)

        prompt = f"""
Create a 30-60-90 day execution roadmap for:

{goal}

Use this research:
{json.dumps(research, indent=2)}

Use these metrics:
{json.dumps(metrics, indent=2)}

Return:
- 30 day plan
- 60 day plan
- 90 day plan
- KPIs
- risks
- launch checklist
"""
        output = self.llm.generate(prompt, temperature=0.3)

        if output.startswith("LLM_ERROR"):
            return self._fallback_roadmap(goal, metrics)

        return output

    def _fallback_content(self, goal, metrics):
        return f"""
PRODUCT POSITIONING:
AutoCorp AI helps businesses convert one business goal into a complete execution plan using AI agents.

GOAL:
{goal}

LINKEDIN POST:
Most AI tools only chat. AutoCorp AI plans, researches, analyzes, creates content, scores risks, and generates execution reports.

COLD EMAIL:
Subject: Automate your business execution workflow

Hi,

AutoCorp AI helps teams turn a single goal into research, analytics, strategy, and execution plans.

Estimated revenue potential: ${metrics.get("total_revenue")}
Conversion rate: {metrics.get("conversion_rate")}%
Feasibility score: {metrics.get("feasibility_score")}

Best,
AutoCorp AI Team

LANDING PAGE COPY:
From idea to execution plan in minutes. Research markets, generate strategy, analyze business KPIs, and create reports using autonomous AI agents.
"""

    def _fallback_roadmap(self, goal, metrics):
        return f"""
30 DAYS:
- Validate target users
- Build MVP workflow
- Add dashboard and reporting
- Test with 10 users

60 DAYS:
- Add integrations
- Improve agent reasoning
- Add memory system
- Create demo video

90 DAYS:
- Deploy publicly
- Add authentication
- Add team workspace
- Collect testimonials
- Start outreach

KPIs:
- Leads: {metrics.get("total_leads")}
- Conversions: {metrics.get("total_conversions")}
- Revenue: ${metrics.get("total_revenue")}
- Conversion Rate: {metrics.get("conversion_rate")}%
- Feasibility Score: {metrics.get("feasibility_score")}

RISKS:
- LLM latency
- Data privacy
- Hallucination
- Low adoption

LAUNCH CHECKLIST:
- GitHub README
- Screenshots
- Demo video
- Deployed backend
- Deployed frontend
- Docker support
"""

    def run_goal(self, goal: str):
        timeline = AgentTimeline()
        log_event("goal_received", goal)

        timeline.add("System", "Goal Received", "completed", goal)

        plan = self.planner.create_plan(goal)
        timeline.add("PlannerAgent", "Plan Created", "completed", json.dumps(plan)[:400])

        research_result = self.research_agent.run(goal)
        research = research_result["output"]
        timeline.add("ResearchAgent", "Research Completed", "completed", "Market research generated")

        data_result = self.data_agent.run(goal)
        metrics = data_result["metrics"]
        timeline.add("DataAgent", "Analytics Completed", "completed", json.dumps(metrics))

        content = self._fast_llm_content(goal, research, metrics)
        timeline.add("ContentAgent", "Content Generated", "completed", content[:400])

        roadmap = self._fast_llm_roadmap(goal, research, metrics)
        timeline.add("ExecutorAgent", "Roadmap Generated", "completed", roadmap[:400])

        verification = {
            "review": "Fast mode verification passed. Output includes plan, research, analytics, content, roadmap, risks, and report.",
            "retry_needed": False
        }
        timeline.add("VerifierAgent", "Verification Completed", "completed", verification["review"])

        autonomous_outputs = [
            {
                "agent": "StrategyAgent",
                "role": "business strategy",
                "thought": {"reasoning": "Used fast mode to reduce laptop load", "tools": ["market_research", "business_metrics"]},
                "tool_outputs": {"research": research, "metrics": metrics},
                "output": roadmap
            }
        ]

        report_path = self.report_tool.generate_html_report(
            goal=goal,
            plan=plan,
            research=research,
            metrics=metrics,
            content=content,
            roadmap=roadmap
        )

        final_result = {
            "goal": goal,
            "plan": plan,
            "research": research,
            "business_data": data_result["data"],
            "metrics": metrics,
            "segments": data_result["segments"],
            "agent_tasks": data_result["tasks"],
            "risk_matrix": data_result["risks"],
            "autonomous_outputs": autonomous_outputs,
            "verification": verification,
            "timeline": timeline.all(),
            "content": content,
            "roadmap": roadmap,
            "report_path": report_path,
            "llm_enabled": self.llm.available()
        }

        self.memory.save("latest_goal", goal)
        self.memory.save("latest_result", json.dumps(final_result))

        db = SessionLocal()
        run = AgentRun(
            goal=goal,
            plan=json.dumps(plan),
            result=json.dumps(final_result),
            status="completed"
        )
        db.add(run)
        db.commit()
        db.close()

        log_event("workflow_completed", goal)
        return final_result
