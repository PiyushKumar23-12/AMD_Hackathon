import re

from app.local.debugger.engine import solve
from app.client import ask_llm
from app.prompt_loader import load_prompt
from app.model_selector import choose_model

DEBUG_WORDS = [
    "debug",
    "fix",
    "bug",
    "error",
    "exception",
    "traceback",
]


def extract_code(prompt):

    if ":" not in prompt:
        return prompt

    code = prompt.split(":", 1)[1]

    code = re.sub(
        r"\b(find|fix|correct)\b.*$",
        "",
        code,
        flags=re.I | re.S,
    )

    return code.strip()

def solve_debug(prompt: str):

    code = extract_code(prompt)

    answer = solve(code)

    if answer is not None and not answer.startswith("SyntaxError"):
        return answer

    return ask_llm(
        system_prompt=load_prompt("debug"),
        user_prompt=prompt,
        model=choose_model("debug"),
        max_tokens=300,
    )

