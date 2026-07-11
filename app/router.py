import json

from app.classifier import classify

from app.handlers.math import solve_math
from app.handlers.sentiment import solve_sentiment
from app.handlers.ner import solve_ner
from app.handlers.debugging import solve_debug
from app.handlers.logic import solve_logic
from app.handlers.factual import solve_factual
from app.handlers.summarizer import solve_summary
from app.handlers.codegen import solve_codegen


def solve_task(task: dict):

    prompt = task["prompt"]

    task_type = classify(prompt)

    if task_type == "math":
        return solve_math(prompt)

    elif task_type == "sentiment":
        return solve_sentiment(prompt)

    elif task_type == "ner":
        return solve_ner(prompt)

    elif task_type == "debug":
        return solve_debug(prompt)

    elif task_type == "logic":
        return solve_logic(prompt)

    elif task_type == "summary":
        return solve_summary(prompt)

    elif task_type == "codegen":
        return solve_codegen(prompt)

    else:
        return solve_factual(prompt)