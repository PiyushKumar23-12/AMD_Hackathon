import re
import sympy as sp

x = sp.Symbol("x")


def solve(text):

    if text.startswith("differentiate"):

        expr = text.replace("differentiate", "").strip()

        return str(sp.diff(sp.sympify(expr), x))

    if text.startswith("integrate"):

        expr = text.replace("integrate", "").strip()

        return str(sp.integrate(sp.sympify(expr), x))

    return None