import math
import re

def solve(text):
    m = re.search(r"area of circle radius (\d+\.?\d*)", text)
    if m:
        r = float(m.group(1))
        return str(math.pi * r * r)

    m = re.search(r"circumference of circle radius (\d+\.?\d*)", text)
    if m:
        r = float(m.group(1))
        return str(2 * math.pi * r)

    m = re.search(r"area of rectangle (\d+\.?\d*) (\d+\.?\d*)", text)
    if m:
        return str(float(m.group(1)) * float(m.group(2)))

    m = re.search(r"area of triangle (\d+\.?\d*) (\d+\.?\d*)", text)
    if m:
        return str(0.5 * float(m.group(1)) * float(m.group(2)))

    return None