from app.client import ask_llm
from app.prompt_loader import load_prompt
from app.model_selector import choose_model


def solve_ner(prompt: str):
    return ask_llm(
        system_prompt=load_prompt("ner"),
        user_prompt=prompt,
        model=choose_model("ner"),
        max_tokens=256,
    )