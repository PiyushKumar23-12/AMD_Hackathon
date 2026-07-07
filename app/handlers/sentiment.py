from app.local.simple_sentiment import detect

from app.client import ask_llm
from app.prompt_loader import load_prompt
from app.model_selector import choose_model


def solve_sentiment(prompt: str):

    local = detect(prompt)

    if local:
        return local

    return ask_llm(
        system_prompt=load_prompt("sentiment"),
        user_prompt=prompt,
        model=choose_model("sentiment"),
        max_tokens=8,
    )