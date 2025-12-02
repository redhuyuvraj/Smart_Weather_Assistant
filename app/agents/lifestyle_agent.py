from .llm_client import call_llm


def lifestyle_advice(weather: dict, plan: str) -> str:
    """Produce concise lifestyle advice using the LLM.

    Returns 2-3 short sentences about clothing, umbrella, and footwear.
    """
    system_prompt = (
        "You are a concise lifestyle assistant. Give short, practical advice (2-3 lines) "
        "about what to wear, whether to carry an umbrella/raincoat, and footwear choices. "
        "Use a friendly, actionable tone and avoid emojis."
    )

    user_prompt = (
        f"Weather details: city={weather.get('city')}, temp={weather.get('temp')} C, "
        f"humidity={weather.get('humidity')}%, conditions={weather.get('weather')}. User plan: {plan}. "
        "Respond in 2-3 short sentences."
    )

    return call_llm(system_prompt, user_prompt)
