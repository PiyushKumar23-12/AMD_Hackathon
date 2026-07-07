import re
from sympy import sympify


def can_solve(expression: str) -> bool:
    """
    Returns True if the prompt looks like a simple mathematical expression.
    """
    expression = expression.strip()

    pattern = r"^[0-9\+\-\*\/\%\(\)\.\s\^]+$"

    return bool(re.match(pattern, expression))


def solve(expression: str):

    expression = expression.replace("^", "**")

    result = sympify(expression)

    return str(result)