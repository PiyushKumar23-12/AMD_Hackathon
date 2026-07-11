import re
import sympy as sp


x = sp.Symbol("x")


def solve(text: str):

    m = re.search(r"solve (.+?)=(.+)", text)

    if not m:
        return None

    lhs = sp.sympify(m.group(1))
    rhs = sp.sympify(m.group(2))

    sol = sp.solve(lhs - rhs)

    return str(sol)