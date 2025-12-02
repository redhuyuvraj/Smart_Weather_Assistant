from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from pathlib import Path
import logging

from app.agents.orchestrator import run_all
from app.agents.crewai_client import run_crewai_flow

BASE_DIR = Path(__file__).resolve().parent.parent

app = FastAPI()
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")

logger = logging.getLogger("uvicorn.error")

class AdviceRequest(BaseModel):
    location: str
    plan: str
    mood: str | None = None
    health_condition: str | None = None


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "result": None})


@app.post("/get-advice", response_class=HTMLResponse)
async def get_advice(
    request: Request,
    location: str = Form(...),
    plan: str = Form(...),
    mood: str = Form(""),
    health_condition: str = Form("")
):
    # Orchestrate agents (weather first, then others in parallel)
    result = run_all(location, plan, mood or None, health_condition or None)

    return templates.TemplateResponse("index.html", {"request": request, "result": result})


@app.post("/api/advice")
async def api_advice(req: AdviceRequest):
    return run_all(req.location, req.plan, req.mood, req.health_condition)


@app.post("/api/crewai-advice")
async def api_crewai_advice(req: AdviceRequest):
    """Demo endpoint that routes the request through the CrewAI adapter.

    Right now `run_crewai_flow` returns explanatory fallback text that
    describes what each CrewAI-style agent would do. If you later install
    the real CrewAI SDK, only that function needs to change.
    """
    context = {
        "location": req.location,
        "plan": req.plan,
        "mood": req.mood,
        "health_condition": req.health_condition,
        # You can also precompute weather and pass it in if you want.
    }

    crew = run_crewai_flow(context)

    return {
        "crewai": {
            "weather": crew.weather,
            "lifestyle": crew.lifestyle,
            "health": crew.health,
            "mood": crew.mood,
            "planner": crew.planner,
        }
    }
