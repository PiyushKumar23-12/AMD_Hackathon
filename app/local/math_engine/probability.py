import re
import math

def solve(text):

    m = re.search(r"combination (\d+) (\d+)", text)
    if m:
        return str(math.comb(int(m.group(1)), int(m.group(2))))

    m = re.search(r"permutation (\d+) (\d+)", text)
    if m:
        return str(math.perm(int(m.group(1)), int(m.group(2))))

    return None