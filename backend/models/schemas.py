from pydantic import BaseModel
from typing import List, Optional


class GoalRequest(BaseModel):
    goal: str
    company_name: Optional[str] = "Demo Company"
    industry: Optional[str] = "Technology"
    target_audience: Optional[str] = "B2B customers"


class TaskItem(BaseModel):
    task_id: int
    agent: str
    task: str
    priority: str


class AgentResponse(BaseModel):
    goal: str
    plan: List[TaskItem]
    result: str
    report_path: Optional[str] = None
