import sympy as sp
import re

def solve(expr: str):
    try:
        expr = re.sub(r"[^0-9a-zA-Z+\-*/().=, ]", "", expr)

        if "=" in expr:
            return None

        result = sp.sympify(expr).evalf()

        if float(result).is_integer():
            return str(int(float(result)))

        return str(result)


    except Exception:
        return None