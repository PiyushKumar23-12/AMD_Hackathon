from app.local.simple_sentiment import classify_sentiment

from app.client import ask_llm
from app.prompt_loader import load_prompt
from app.model_selector import choose_model


def solve_sentiment(prompt: str):

    ans = classify_sentiment(prompt)

    if ans is not None:
        return ans
    for _ in range(2):
        answer = ask_llm(
            load_prompt("sentiment"),
            prompt,
            choose_model("sentiment"),
            128).strip()

        if answer.strip():
            break
    if not answer:
        return "Neutral"

    answer = answer.strip()

    lines = answer.splitlines()
    if not lines:
        return "Neutral"

    answer = lines[0].strip()

    mapping = {
        "Positive": "Positive",
        "Negative": "Negative",
        "Neutral": "Neutral",
        "Mixed": "Neutral",
    }

    return mapping.get(answer, "Neutral")
