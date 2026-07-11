import re

YES = {"yes", "true"}
NO = {"no", "false"}


def solve(prompt: str):

    text = prompt.lower().strip()

    m = re.search(
        r"all (\w+) are (\w+).*?(\w+) is a[n]? (\w+).*?is \3 a[n]? (\w+)",
        text,
        re.DOTALL,
    )

    if m:
        group1 = m.group(1)
        group2 = m.group(2)
        obj = m.group(3)
        obj_type = m.group(4)
        query = m.group(5)

        if group1 == obj_type and group2 == query:
            return "Yes"

    m = re.search(
        r"no (\w+) are (\w+).*?(\w+) is a[n]? (\w+).*?is \3 a[n]? (\w+)",
        text,
        re.DOTALL,
    )

    if m:

        forbidden = m.group(2)

        if forbidden == m.group(5):
            return "No"

    return None