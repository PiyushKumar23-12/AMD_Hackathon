from app.classifier import classify
from app.validator import clean_response
from app.cache import get, put

from app.handlers.factual import solve_factual
from app.handlers.math import solve_math
from app.handlers.summarizer import solve_summary
from app.handlers.sentiment import solve_sentiment
from app.handlers.ner import solve_ner
from app.handlers.logic import solve_logic
from app.handlers.codegen import solve_codegen
from app.handlers.debugging import solve_debug

HANDLERS = {
    "math": solve_math,
    "summary": solve_summary,
    "sentiment": solve_sentiment,
    "ner": solve_ner,
    "logic": solve_logic,
    "codegen": solve_codegen,
    "debug": solve_debug,
    "factual": solve_factual,
}


def solve_task(task):

    prompt = task["prompt"]

    cached = get(prompt)

    if cached:
        return cached

    task_type = classify(prompt)

    handler = HANDLERS.get(
        task_type,
        solve_factual,
    )

    answer = handler(prompt)

    answer = clean_response(answer)

    put(prompt, answer)

    return answer