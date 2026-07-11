from app.config import ALLOWED_MODELS


def choose_model(task: str):
    if not ALLOWED_MODELS:
        raise RuntimeError("No allowed models provided by the evaluation harness.")

    preferences = {
        "math": 0,
        "sentiment": 0,
        "ner": 0,
        "debug": 0,
        "summary": 1,
        "factual": 1,
        "logic": -1,
        "codegen": -1,
    }

    idx = preferences.get(task, 0)

    if idx == -1:
        return ALLOWED_MODELS[-1]

    return ALLOWED_MODELS[min(idx, len(ALLOWED_MODELS) - 1)]