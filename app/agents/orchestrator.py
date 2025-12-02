"""A lightweight CrewAI-like orchestrator simulator.

This module runs a simple agent pipeline:
- Weather Agent (fetches weather)
- Parallel agents: Lifestyle, Health, Mood, Planner

It returns a combined structured response. This simulates CrewAI by clearly
separating agents, passing the weather output to others, and aggregating results.
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Dict, Any

from app.agents.weather_agent import get_weather_insights
from app.agents.lifestyle_agent import lifestyle_advice
from app.agents.health_agent import health_advice
from app.agents.mood_agent import mood_advice
from app.agents.planner_agent import planner_advice


def _run_agent(agent_fn, *args, **kwargs):
    try:
        return agent_fn(*args, **kwargs)
    except Exception as e:
        return f"(agent error: {e})"


def run_all(location: str, plan: str, mood: str | None = None, health_condition: str | None = None) -> Dict[str, Any]:
    """Run the full agent pipeline and return aggregated outputs.

    Weather agent always runs first (it may call external API). The remaining
    agents run concurrently and receive the weather dict plus user inputs.
    """
    # Step 1: Weather
    weather = _run_agent(get_weather_insights, location)

    # Step 2: Parallel agents
    results: Dict[str, Any] = {"weather": weather}

    agents = {
        "lifestyle": (lifestyle_advice, (weather, plan), {}),
        "health": (health_advice, (weather, health_condition), {}),
        "mood": (mood_advice, (weather, mood), {}),
        "planner": (planner_advice, (weather, plan), {}),
    }

    with ThreadPoolExecutor(max_workers=4) as ex:
        futures = {ex.submit(_run_agent, fn, *args, **kwargs): name for name, (fn, args, kwargs) in agents.items()}
        for fut in as_completed(futures):
            name = futures[fut]
            try:
                results[name] = fut.result()
            except Exception as e:
                results[name] = f"(agent error: {e})"

    return results
