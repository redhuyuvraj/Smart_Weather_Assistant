from .llm_client import call_llm


def health_advice(weather: dict, health_condition: str | None) -> str:
    """Use the LLM to give safe, general health precautions based on weather.

    Keep responses short (2-3 lines). Include hydration, food, and basic precautions.
    """
    system_prompt = (
        "You are a cautious health advisor (not a doctor). Give general, safe advice "
        "in 2-3 short lines about hydration, food choices, and precautions based on weather. "
        "Always include a short disclaimer: 'not medical advice'."
    )

    cond = weather.get("weather")
    user_prompt = (
        f"Weather: temp={weather.get('temp')} C, humidity={weather.get('humidity')}%, "
        f"conditions={cond}. User health condition: {health_condition or 'none'}. "
        "Provide 2-3 short, non-diagnostic precautions and one concise tip."
    )

    return call_llm(system_prompt, user_prompt)
