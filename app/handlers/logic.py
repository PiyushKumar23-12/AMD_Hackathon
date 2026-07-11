from app.client import ask_llm
from app.prompt_loader import load_prompt
from app.model_selector import choose_model
from app.local.debugger.engine import solve


def solve_logic(prompt: str):
    return ask_llm(
        system_prompt=load_prompt("logic"),
        user_prompt=prompt,
        model=choose_model("logic"),
        max_tokens=256,
    )

