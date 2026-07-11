import re
from app.local.math_engine.engine import solve

from app.client import ask_llm
from app.prompt_loader import load_prompt
from app.model_selector import choose_model


def solve_math(prompt):

    expr = prompt

    expr = re.sub(
        r"^(calculate|compute|evaluate|solve)\s*",
        "",
        expr,
        flags=re.I,
    )

    expr = expr.rstrip(".?")

    ans = solve(expr)

    if ans is not None:
        return ans

    return ask_llm(
        load_prompt("math"),
        expr,
        choose_model("math"),
        100,
    )


