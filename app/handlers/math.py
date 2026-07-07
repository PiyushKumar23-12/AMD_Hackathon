from app.local.arithmetic import can_solve, solve
from app.client import ask_llm
from app.prompt_loader import load_prompt
from app.model_selector import choose_model


def solve_math(prompt: str):
    if can_solve(prompt):
        try:
            return solve(prompt)
        except Exception:
            pass

    return ask_llm(
        system_prompt=load_prompt("math"),
        user_prompt=prompt,
        model=choose_model("math"),
        max_tokens=64,
    )