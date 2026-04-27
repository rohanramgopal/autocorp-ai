import pandas as pd
import numpy as np
from faker import Faker

fake = Faker()


class DataTool:
    def generate_business_metrics(self, goal: str):
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

        leads = np.random.randint(500, 3000, size=12)
        conversion_rate = np.random.uniform(0.06, 0.22, size=12)
        conversions = (leads * conversion_rate).astype(int)
        revenue = conversions * np.random.randint(150, 850)
        churn = np.random.uniform(2.5, 9.5, size=12).round(2)
        cac = np.random.randint(20, 160, size=12)
        ltv = np.random.randint(500, 3500, size=12)

        df = pd.DataFrame({
            "month": months,
            "leads": leads,
            "conversions": conversions,
            "estimated_revenue": revenue,
            "churn_rate": churn,
            "cac": cac,
            "ltv": ltv
        })

        return df

    def calculate_scores(self, df):
        total_leads = int(df["leads"].sum())
        total_conversions = int(df["conversions"].sum())
        total_revenue = int(df["estimated_revenue"].sum())
        avg_churn = round(float(df["churn_rate"].mean()), 2)
        avg_cac = round(float(df["cac"].mean()), 2)
        avg_ltv = round(float(df["ltv"].mean()), 2)

        conversion_rate = round((total_conversions / total_leads) * 100, 2)
        ltv_cac_ratio = round(avg_ltv / avg_cac, 2)

        feasibility_score = min(
            100,
            int((conversion_rate * 3) + (ltv_cac_ratio * 12) + (100 - avg_churn))
        )

        if feasibility_score >= 80:
            feasibility = "Excellent"
        elif feasibility_score >= 65:
            feasibility = "High"
        elif feasibility_score >= 45:
            feasibility = "Medium"
        else:
            feasibility = "Low"

        return {
            "total_leads": total_leads,
            "total_conversions": total_conversions,
            "total_revenue": total_revenue,
            "conversion_rate": conversion_rate,
            "avg_churn": avg_churn,
            "avg_cac": avg_cac,
            "avg_ltv": avg_ltv,
            "ltv_cac_ratio": ltv_cac_ratio,
            "feasibility_score": feasibility_score,
            "feasibility": feasibility
        }

    def generate_customer_segments(self):
        return [
            {
                "segment": "Startup Founders",
                "pain_point": "Too many manual decisions",
                "value": "Automated execution roadmap",
                "priority": "High"
            },
            {
                "segment": "Sales Teams",
                "pain_point": "Slow outreach planning",
                "value": "AI-generated campaigns",
                "priority": "High"
            },
            {
                "segment": "Operations Managers",
                "pain_point": "Fragmented workflow tools",
                "value": "Centralized agent execution",
                "priority": "Medium"
            },
            {
                "segment": "Business Analysts",
                "pain_point": "Manual research and reports",
                "value": "Instant insights and dashboards",
                "priority": "High"
            }
        ]

    def generate_tasks(self):
        statuses = ["Completed", "Running", "Pending", "Needs Review"]
        owners = ["Planner Agent", "Research Agent", "Data Agent", "Content Agent", "Executor Agent"]
        tasks = []

        for i in range(1, 13):
            tasks.append({
                "id": i,
                "task": fake.bs().title(),
                "owner": np.random.choice(owners),
                "status": np.random.choice(statuses),
                "risk": np.random.choice(["Low", "Medium", "High"]),
                "eta_days": int(np.random.randint(1, 12))
            })

        return tasks

    def generate_risk_matrix(self):
        return [
            {"risk": "Hallucinated output", "probability": 72, "impact": 86, "mitigation": "Add verification and citations"},
            {"risk": "Poor tool execution", "probability": 48, "impact": 78, "mitigation": "Add retries and fallback tools"},
            {"risk": "Data privacy issue", "probability": 35, "impact": 92, "mitigation": "Mask sensitive fields"},
            {"risk": "Low adoption", "probability": 58, "impact": 65, "mitigation": "Improve UX and onboarding"},
            {"risk": "High infrastructure cost", "probability": 44, "impact": 61, "mitigation": "Use async workers and caching"}
        ]
