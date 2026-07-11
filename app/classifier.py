import re

def contains(text, words):
    return any(w in text for w in words)

def classify(prompt: str) -> str:

    p = prompt.lower().strip()

    if re.fullmatch(r"[0-9+\-*/%^().=\s!]+", p):
        return "math"

    debug_words = [
        "debug",
        "fix",
        "bug",
        "error",
        "exception",
        "traceback",
        "syntaxerror",
        "nameerror",
        "typeerror",
        "compile",
        "compiler",
        "segmentation fault",
        "nullpointer",
        "stack trace",
    ]

    if contains(p, debug_words):
        return "debug"

    code_words = [
        "write",
        "implement",
        "generate",
        "create",
        "python",
        "java",
        "c++",
        "javascript",
        "function",
        "class",
        "program",
        "algorithm",
    ]

    if contains(p, code_words):
        return "codegen"

    summary_words = [
        "summarize",
        "summarise",
        "summary",
        "condense",
        "brief",
        "shorten",
        "tl;dr",
    ]

    if contains(p, summary_words):
        return "summary"

    sentiment_words = [
        "sentiment",
        "positive",
        "negative",
        "neutral",
        "emotion",
        "love", "like", "hate", "dislike",
        "good", "great", "excellent", "amazing",
        "awesome", "fantastic", "wonderful",
        "bad", "terrible", "awful", "worst",
        "best", "poor", "disappointing",
        "happy", "sad", "regret",
        "recommend", "recommended",
        "average", "nothing special",
        "boring", "delightful", "pleasant",
        "horrible", "excellent"
    ]

    if p.lower().startswith(("who", "what", "when", "where", "which")):
        return "factual"

    if contains(p, sentiment_words):
        return "sentiment"

    ner_words = [
        "extract",
        "entity",
        "entities",
        "named entity",
        "person",
        "organization",
        "organisation",
        "location",
        "date",
        "company",
    ]

    if contains(p, ner_words):
        return "ner"

    logic_words = [
        "therefore",
        "deduce",
        "reason",
        "logic",
        "puzzle",
        "if all",
        "all",
        "none",
        "every",
        "always",
        "never",
    ]

    if contains(p, logic_words):
        return "logic"

    math_words = [
        "calculate",
        "solve",
        "integral",
        "integrate",
        "derivative",
        "differentiate",
        "matrix",
        "equation",
        "probability",
        "percentage",
        "factorial",
        "gcd",
        "lcm",
        "mean",
        "median",
        "mode",
        "sqrt",
    ]

    if contains(p, math_words):
        return "math"

    return "factual"