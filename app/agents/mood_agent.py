from .llm_client import call_llm


def mood_advice(weather: dict, mood: str | None) -> str:
    """Ask the LLM for a short music and activity recommendation based on weather and mood.

    Return should be 1-2 short suggestions: music and one activity.
    """
    system_prompt = (
        "You are a friendly mood & activity recommender. Given simple weather and user mood, "
        "suggest one music style and one short activity that match both. Reply in 1-2 short sentences."
    )

    user_prompt = (
        f"Weather: {weather.get('weather')}, temp={weather.get('temp')} C. "
        f"User mood: {mood or 'neutral'}. Provide a short music type and one activity suggestion."
    )

    return call_llm(system_prompt, user_prompt)
