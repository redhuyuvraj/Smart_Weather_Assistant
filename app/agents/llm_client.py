"""Simple LLM client wrapper with a safe local fallback.

This helper will try to call OpenAI if `OPENAI_API_KEY` is present and the
`openai` package is available. If not, it returns a deterministic, concise
fallback based on the prompt so the app can be used locally without secrets.
"""
import os
import logging

logger = logging.getLogger(__name__)


def call_llm(system_prompt: str, user_prompt: str, max_tokens: int = 200, temperature: float = 0.6) -> str:
    """Call the LLM or return a safe fallback string.

    Args:
        system_prompt: system role prompt
        user_prompt: the user prompt / instructions

    Returns:
        str: generated text
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        try:
            import openai

            openai.api_key = api_key
            # use ChatCompletion for broad compatibility
            resp = openai.ChatCompletion.create(
                model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                max_tokens=max_tokens,
                temperature=temperature,
            )
            text = resp.choices[0].message.content.strip()
            return text
        except Exception as e:
            logger.exception("OpenAI call failed, falling back: %s", e)

    # Fallback: produce a short, deterministic reply using the user prompt
    # Keep it concise so the agents using this helper have something to show.
    fallback = []
    fallback.append(user_prompt.splitlines()[0][:240])
    fallback.append("(fallback response - no LLM available)")
    return " \n".join(fallback)
