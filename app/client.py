from openai import OpenAI
from app.config import (
    FIREWORKS_API_KEY,
    FIREWORKS_BASE_URL,
    ALLOWED_MODELS,
)

client = OpenAI(
    api_key=FIREWORKS_API_KEY,
    base_url=FIREWORKS_BASE_URL,
)


def ask_llm(
    system_prompt: str,
    user_prompt: str,
    model: str | None = None,
    max_tokens: int = 256,
):
    if model is None:
        if not ALLOWED_MODELS:
            raise RuntimeError("No models provided by the evaluation harness.")
        model = ALLOWED_MODELS[0]

    response = client.chat.completions.create(
        model=model,
        temperature=0,
        max_tokens=max_tokens,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    )

    return response.choices[0].message.content or ""