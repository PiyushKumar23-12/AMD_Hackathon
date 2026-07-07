import re


def classify(prompt: str) -> str:

    p = prompt.lower().strip()

    # ---------- PURE MATH ----------
    if re.fullmatch(r"[0-9\+\-\*/%\(\)\.\^\s=]+", p):
        return "math"

    # ---------- CODE ----------
    code_words = [
        "def ",
        "class ",
        "python",
        "java",
        "c++",
        "javascript",
        "function",
        "bug",
        "traceback",
        "exception",
        "error",
        "stack",
    ]

    if any(x in p for x in code_words):

        if any(x in p for x in [
            "fix",
            "debug",
            "error",
            "traceback",
            "exception",
            "bug",
        ]):
            return "debug"

        return "codegen"

    # ---------- SUMMARY ----------

    if any(x in p for x in [
        "summarize",
        "summarise",
        "summary",
        "condense",
        "one sentence",
        "brief",
    ]):
        return "summary"

    # ---------- SENTIMENT ----------

    if any(x in p for x in [
        "sentiment",
        "positive",
        "negative",
        "neutral",
    ]):
        return "sentiment"

    # ---------- NER ----------

    if any(x in p for x in [
        "entity",
        "entities",
        "person",
        "organization",
        "location",
        "date",
    ]):
        return "ner"

    # ---------- LOGIC ----------

    if any(x in p for x in [
        "therefore",
        "deduce",
        "logic",
        "reason",
        "puzzle",
    ]):
        return "logic"

    # ---------- MATH WORDS ----------

    if any(x in p for x in [
        "calculate",
        "solve",
        "integral",
        "derivative",
        "matrix",
        "equation",
        "probability",
        "percentage",
    ]):
        return "math"

    return "factual"