import re

def clean(prompt: str) -> str:
    text = prompt.lower()

    replacements = {
        "×": "*",
        "÷": "/",
        "^": "**",
        "plus": "+",
        "minus": "-",
        "multiplied by": "*",
        "times": "*",
        "divided by": "/",
    }

    for k, v in replacements.items():
        text = text.replace(k, v)

    return text.strip()