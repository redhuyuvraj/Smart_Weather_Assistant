from .llm_client import call_llm


def planner_advice(weather: dict, plan: str, time: str | None = None) -> str:
    """Use the LLM to suggest timing and practical planner tips based on weather and plan.

    Keep it short (2-3 lines): when to leave, timing adjustments, and one practical tip.
    """
    system_prompt = (
        "You are a practical planner assistant. Given weather and a user's plan, suggest when to leave, "
        "any timing adjustments due to weather, and one practical tip (e.g., book a cab early). "
        "Answer in 2-3 short sentences."
    )

    user_prompt = (
        f"Weather: condition={weather.get('weather')}, temp={weather.get('temp')} C, "
        f"humidity={weather.get('humidity')}%. User plan: {plan}. Planned time: {time or 'not provided'}. "
        "Give concise timing and one practical tip."
    )

    return call_llm(system_prompt, user_prompt)
