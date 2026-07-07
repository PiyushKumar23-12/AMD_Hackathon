from app.client import ask_llm
from app.prompt_loader import load_prompt
from app.model_selector import choose_model


def solve_debug(prompt):

    prompt += (
        "\n\nReturn ONLY corrected code."
    )

    return ask_llm(
        load_prompt("debug"),
        prompt,
        choose_model("debug"),
        256,
    )