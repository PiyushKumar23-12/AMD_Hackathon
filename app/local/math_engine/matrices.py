import re
import sympy as sp

def solve(text):

    if "determinant" in text:

        nums = list(map(int, re.findall(r"-?\d+", text)))

        if len(nums) == 4:
            M = sp.Matrix([[nums[0], nums[1]],
                           [nums[2], nums[3]]])

            return str(M.det())

    return None