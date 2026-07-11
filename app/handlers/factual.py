from app.client import ask_llm
from app.prompt_loader import load_prompt
from app.model_selector import choose_model
from app.local.debugger.engine import solve


def solve_factual(prompt):

    return ask_llm(
        load_prompt("factual"),
        prompt,
        choose_model("factual"),
        128,
    )

