from app.config import ALLOWED_MODELS


def choose_model(task):

    if not ALLOWED_MODELS:
        raise RuntimeError(
            "No models available."
        )

    return ALLOWED_MODELS[0]