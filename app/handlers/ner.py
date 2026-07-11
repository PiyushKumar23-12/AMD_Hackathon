import json

from app.local.simple_ner import extract_entities
from app.client import ask_llm
from app.prompt_loader import load_prompt
from app.model_selector import choose_model
from app.local.debugger.engine import solve


def solve_ner(prompt):

    result = extract_entities(prompt)

    total = sum(len(v) for v in result.values())

    if total > 0:
        return json.dumps(result)

    return ask_llm(
        load_prompt("ner"),
        prompt,
        choose_model("ner"),
        128,
    )
