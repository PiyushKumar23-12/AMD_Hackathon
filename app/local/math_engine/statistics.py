import statistics
import re


def solve(text):

    nums = [float(x) for x in re.findall(r"\d+\.?\d*", text)]

    if not nums:
        return None

    if "average" in text or "mean" in text:
        return str(statistics.mean(nums))

    if "median" in text:
        return str(statistics.median(nums))

    if "mode" in text:
        return str(statistics.mode(nums))

    return None