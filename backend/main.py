from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.config import APP_NAME, APP_VERSION
from backend.core.database import init_db, SessionLocal, AgentRun
from backend.core.llm import OllamaLLM
from backend.agents.orchestrator import AutoCorpOrchestrator
from backend.models.schemas import GoalRequest

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="AutoCorp AI - Autonomous Multi-Agent Business Operations Platform"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

init_db()
orchestrator = AutoCorpOrchestrator()
llm = OllamaLLM()


@app.get("/")
def home():
    return {
        "app": APP_NAME,
        "version": APP_VERSION,
        "status": "running",
        "message": "AutoCorp AI backend is live",
        "llm_enabled": llm.available()
    }


@app.post("/run-goal")
def run_goal(request: GoalRequest):
    result = orchestrator.run_goal(request.goal)
    return result


@app.get("/runs")
def get_runs():
    db = SessionLocal()
    runs = db.query(AgentRun).order_by(AgentRun.created_at.desc()).all()
    db.close()

    return [
        {
            "id": run.id,
            "goal": run.goal,
            "status": run.status,
            "created_at": str(run.created_at)
        }
        for run in runs
    ]


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": APP_NAME,
        "llm_enabled": llm.available()
    }
