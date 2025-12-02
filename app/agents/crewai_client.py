"""
Optional CrewAI adapter (scaffold only).

This module shows where and how you would plug CrewAI into the existing
multi‑agent architecture, without requiring CrewAI to be installed.

Usage in report / viva:
- Mention that this file is the abstraction layer for a future CrewAI integration.
- In production you would:
    - install `crewai` / `crewai-tools`
    - replace the dummy implementations below with real Crew / Agent / Task objects.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Any, List, Optional
import logging

logger = logging.getLogger(__name__)


@dataclass
class CrewResult:
    """Simple container for multi‑agent outputs."""

    weather: str
    lifestyle: str
    health: str
    mood: str
    planner: str


def is_crewai_enabled() -> bool:
    """Return True if real CrewAI integration is available.

    Currently this always returns False to avoid import errors.
    In a real setup you would:
      - try to import `crewai`
      - check for required env vars / API keys
    """
    try:
        import crewai  # type: ignore  # noqa: F401
    except Exception:
        return False
    return True


def run_crewai_flow(context: Dict[str, Any]) -> CrewResult:
    """Run the CrewAI multi‑agent flow (conceptual only).

    Args:
        context: dictionary containing at least:
            - location
            - plan
            - mood (optional)
            - health_condition (optional)
            - weather (optional pre‑fetched data)

    Returns:
        CrewResult with string outputs from each conceptual agent.

    Notes for future work:
        - Define Agents: WeatherAgent, LifestyleAgent, HealthAgent, MoodAgent, PlannerAgent.
        - Group them in a Crew with a shared goal.
        - Define Tasks for each agent and run the Crew.
    """

    if not is_crewai_enabled():
        # Fallback behaviour: describe what would happen.
        location = context.get("location", "the given location")
        plan = context.get("plan", "the user plan")
        mood = context.get("mood") or "user mood (if provided)"
        health_condition = context.get("health_condition") or "health condition (if provided)"

        logger.info("CrewAI not installed; returning explanatory fallback from run_crewai_flow().")

        return CrewResult(
            weather=f"CrewAI WeatherAgent would fetch detailed forecast for {location}.",
            lifestyle=(
                "CrewAI LifestyleAgent would analyze the forecast and the plan "
                f"'{plan}' to suggest clothing, umbrella and footwear."
            ),
            health=(
                "CrewAI HealthAgent would combine humidity / temperature with "
                f"'{health_condition}' to produce general precautions."
            ),
            mood=(
                "CrewAI MoodAgent would use the weather and "
                f"'{mood}' to suggest music and activities."
            ),
            planner=(
                "CrewAI PlannerAgent would coordinate all other agents and suggest "
                "when to leave, whether to pre‑book transport, and any timing tweaks."
            ),
        )

    # --- Real CrewAI integration goes here (pseudo‑code) ---
    #
    # from crewai import Agent, Crew, Task
    #
    # weather_agent = Agent(...)
    # lifestyle_agent = Agent(...)
    # health_agent = Agent(...)
    # mood_agent = Agent(...)
    # planner_agent = Agent(...)
    #
    # crew = Crew(
    #     agents=[weather_agent, lifestyle_agent, health_agent, mood_agent, planner_agent],
    #     tasks=[...],
    # )
    #
    # crew_result = crew.run(context)
    # return CrewResult(
    #     weather=crew_result["weather"],
    #     lifestyle=crew_result["lifestyle"],
    #     health=crew_result["health"],
    #     mood=crew_result["mood"],
    #     planner=crew_result["planner"],
    # )
    #
    # For now we should never reach this block because is_crewai_enabled()
    # will return False when crewai is not installed.

    raise RuntimeError("CrewAI integration stub reached unexpectedly.")

"""Scaffold CrewAI adapter (no-op fallback).

This file provides a minimal adapter interface that shows where CrewAI SDK calls
would be placed. It intentionally does not require CrewAI credentials so the
project can be demonstrated without access to the real service.

How to use (conceptual):

1. Install CrewAI SDK (pseudo): `pip install crewai` (replace with real package)
2. Set CREWAI_API_KEY environment variable.
3. Replace the stubbed implementations below with actual SDK calls.

This adapter exposes:
- `init_crewai(api_key: str)` to initialize client (optional)
- `run_agent_via_crewai(agent_name: str, system: str, user: str)` to run a single agent
- `orchestrate_with_crewai(agents, inputs)` to demonstrate how orchestration could be delegated

For the project demo we keep a fallback that logs the intended calls and returns
the same deterministic fallback used by `llm_client`.
"""
from typing import Any, Dict, List, Tuple, Optional
import os
import logging

logger = logging.getLogger(__name__)

# Try to import a hypothetical CrewAI SDK. If not present, we'll keep using
# fallbacks so the repository runs without CrewAI installed.
_crewai = None
try:
    import crewai  # type: ignore
    _crewai = crewai.Client(api_key=os.getenv("CREWAI_API_KEY"))
except Exception:
    _crewai = None

from .llm_client import call_llm


def init_crewai(api_key: Optional[str] = None) -> Any:
    """Initialize and return a CrewAI client instance (scaffold).

    If the real CrewAI SDK is installed, this should return the client object.
    Otherwise returns None and logs a message.
    """
    if _crewai is not None:
        return _crewai
    if api_key:
        logger.info("CrewAI SDK not installed; received api_key but cannot initialize locally.")
    else:
        logger.info("CrewAI SDK not available; running in scaffold/fallback mode.")
    return None


def run_agent_via_crewai(agent_name: str, system_prompt: str, user_prompt: str) -> str:
    """Run a named agent via CrewAI (scaffold).

    Real implementation would call the SDK's agent execution API and return
    the agent output. Here we log the intended call and fallback to the LLM
    helper so the app remains functional without CrewAI.
    """
    logger.debug("[crewai scaffold] run_agent: %s", agent_name)
    logger.debug("system: %s", system_prompt[:240])
    logger.debug("user: %s", user_prompt[:240])

    if _crewai is not None:
        # This is a placeholder — replace with actual SDK usage when available.
        try:
            resp = _crewai.run_agent(agent_name=agent_name, system=system_prompt, user=user_prompt)
            return resp.get("output", str(resp))
        except Exception as e:
            logger.exception("CrewAI run_agent failed: %s", e)

    # Fallback to call_llm so the app still gives meaningful output
    return call_llm(system_prompt, user_prompt)


def orchestrate_with_crewai(agents: List[Tuple[str, Dict[str, str]]], shared_inputs: Dict[str, Any]) -> Dict[str, str]:
    """Scaffold orchestration: call multiple CrewAI agents and collect outputs.

    `agents` is a list of tuples (agent_name, {'system':..., 'user':...}).
    `shared_inputs` can be used to build prompts dynamically.

    Returns a mapping agent_name -> output string.
    """
    outputs: Dict[str, str] = {}
    for agent_name, prompts in agents:
        system = prompts.get("system", "")
        user = prompts.get("user", "")
        # allow prompt templating with shared_inputs if needed
        try:
            user_fmt = user.format(**shared_inputs)
        except Exception:
            user_fmt = user
        outputs[agent_name] = run_agent_via_crewai(agent_name, system, user_fmt)
    return outputs
