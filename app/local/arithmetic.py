import math
import re
import statistics
from fractions import Fraction

import sympy as sp


def solve_math(prompt: str):
    text = prompt.lower().strip()

    text = text.replace("^", "**")
    text = text.replace("×", "*")
    text = text.replace("÷", "/")

    # Percentage
    m = re.search(r"(\d+(\.\d+)?)\s*%\s*of\s*(\d+(\.\d+)?)", text)
    if m:
        return str(float(m.group(1)) * float(m.group(3)) / 100)

    # Factorial
    m = re.search(r"(\d+)\s*!", text)
    if m:
        return str(math.factorial(int(m.group(1))))

    # Square root
    m = re.search(r"sqrt\((.*?)\)", text)
    if m:
        return str(math.sqrt(float(m.group(1))))

    m = re.search(r"square root of (\d+(\.\d+)?)", text)
    if m:
        return str(math.sqrt(float(m.group(1))))

    # Average
    m = re.search(r"(average|mean) of ([\d,\s\.]+)", text)
    if m:
        nums = [float(x) for x in re.findall(r"\d+\.?\d*", m.group(2))]
        return str(statistics.mean(nums))

    # Median
    m = re.search(r"median of ([\d,\s\.]+)", text)
    if m:
        nums = [float(x) for x in re.findall(r"\d+\.?\d*", m.group(1))]
        return str(statistics.median(nums))

    # Mode
    m = re.search(r"mode of ([\d,\s\.]+)", text)
    if m:
        nums = [float(x) for x in re.findall(r"\d+\.?\d*", m.group(1))]
        return str(statistics.mode(nums))

    # GCD
    m = re.search(r"gcd of (\d+) and (\d+)", text)
    if m:
        return str(math.gcd(int(m.group(1)), int(m.group(2))))

    # LCM
    m = re.search(r"lcm of (\d+) and (\d+)", text)
    if m:
        return str(math.lcm(int(m.group(1)), int(m.group(2))))

    # Fraction
    m = re.search(r"(\d+)\s*/\s*(\d+)\s*\+\s*(\d+)\s*/\s*(\d+)", text)
    if m:
        a = Fraction(int(m.group(1)), int(m.group(2)))
        b = Fraction(int(m.group(3)), int(m.group(4)))
        return str(a + b)

    # Generic arithmetic
    try:
        expr = re.sub(r"[^0-9\+\-\*/\(\)\.\*\* ]", "", text)
        if expr:
            return str(sp.sympify(expr).evalf())
    except Exception:
        pass

    return None