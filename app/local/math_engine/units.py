import re

def solve(text):

    m = re.search(r"(\d+)\s*km to m", text)
    if m:
        return str(int(m.group(1)) * 1000)

    m = re.search(r"(\d+)\s*m to km", text)
    if m:
        return str(int(m.group(1)) / 1000)

    m = re.search(r"(\d+)\s*hours? to seconds", text)
    if m:
        return str(int(m.group(1)) * 3600)

    m = re.search(r"(\d+)\s*minutes? to seconds", text)
    if m:
        return str(int(m.group(1)) * 60)

    return None