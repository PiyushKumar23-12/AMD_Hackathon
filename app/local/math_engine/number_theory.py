import math
import re


def solve(text):

    m = re.search(r"(\d+)!", text)

    if m:
        return str(math.factorial(int(m.group(1))))

    m = re.search(r"gcd of (\d+) and (\d+)", text)

    if m:
        return str(math.gcd(int(m.group(1)), int(m.group(2))))

    m = re.search(r"lcm of (\d+) and (\d+)", text)

    if m:
        return str(math.lcm(int(m.group(1)), int(m.group(2))))

    return None