# Smart Weather Assistant


Minimal FastAPI app that demonstrates a multi-agent workflow: weather, lifestyle,
health, mood and planner agents produce concise advice based on location & plan.

Agentic AI details
-------------------
- Agent style: The project implements "manual agents" (small Python functions) for each responsibility:
	- `weather_agent` — fetches weather (OpenWeather API or mocked fallback)
	- `lifestyle_agent` — clothing / umbrella advice (LLM-backed)
	- `health_agent` — precautionary health tips (LLM-backed)
	- `mood_agent` — music & activity suggestions (LLM-backed)
	- `planner_agent` — timing / travel tips (LLM-backed)

- Orchestration: A lightweight CrewAI-style orchestrator is provided in `app/agents/orchestrator.py`.
	It runs the Weather agent first and then runs the other agents in parallel, aggregating results.
	This simulates a multi-agent framework (CrewAI) without requiring external services.

- LLM integration: `app/agents/llm_client.py` is a thin wrapper that will call OpenAI when
	`OPENAI_API_KEY` is set. It also contains a deterministic fallback so the app runs without keys.

Run locally (PowerShell)

```powershell
cd D:\Weather\smart_weather_assistant
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt

# (optional) set env vars for real APIs
$env:WEATHER_API_KEY="your_openweather_key"
$env:OPENAI_API_KEY="your_openai_key"

uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000 in your browser.

Testing
-------
Run tests (pytest is set up):

```powershell
$env:PYTHONPATH = "D:\Weather\smart_weather_assistant"
.\venv\Scripts\Activate.ps1
pytest -q
```

How to enable CrewAI (optional)
-------------------------------
If your lab requires using CrewAI specifically, you have two choices:

1. Integrate CrewAI SDK / API: implement `app/agents/crewai_client.py` that wraps the CrewAI SDK calls and
	 update agents to call that adapter. You'll need your CrewAI API key and SDK docs. This typically replaces
	 `llm_client.call_llm` with a call to the CrewAI orchestration primitives.

2. Keep the current project and mention in your report that you implemented a CrewAI-like orchestrator
	 (`app/agents/orchestrator.py`) which demonstrates the same agent division of responsibility and
	 parallel execution model. This is acceptable when CrewAI access isn't available.

Deployment (Railway / Render)
----------------------------
1. Commit and push this repo to GitHub.
2. Create a new project on Railway (or Render) and link the GitHub repo.
3. Add environment variables in the hosting dashboard:
	 - `WEATHER_API_KEY` (optional)
	 - `OPENAI_API_KEY` (optional)
4. Railway/Render will detect Python and start the app using the `Procfile` which runs uvicorn.

Quick git commands (local)
--------------------------
```powershell
cd D:\Weather\smart_weather_assistant
git init
git add .
git commit -m "Initial Smart Weather Assistant"
# create remote on GitHub and then:
git remote add origin https://github.com/<youruser>/smart_weather_assistant.git
git branch -M main
git push -u origin main
```

Deliverables for submission
--------------------------
- A short README (this file).
- A 2-minute demo script (I can prepare one).
- 3 slides summarizing: Problem, Agentic Architecture, Demo & Results.

If you want, I can now:
- (A) Prepare the 2-minute demo script + 3 slides outline, or
- (B) Add a `crewai_client.py` adapter scaffold (no key required) so your code shows exactly where CrewAI would plug in, or
- (C) Commit and create a local git commit and show exact push commands for GitHub.

Choose A, B or C and I'll continue.

