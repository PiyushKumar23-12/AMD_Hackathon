from app.client import ask_llm
from app.prompt_loader import load_prompt
from app.model_selector import choose_model


def solve_summary(prompt: str):
    return ask_llm(
        system_prompt=load_prompt("summary"),
        user_prompt=prompt,
        model=choose_model("summary"),
        max_tokens=100,
    )

