POSITIVE = {
    "good",
    "great",
    "excellent",
    "love",
    "happy",
    "amazing",
    "awesome",
    "fantastic",
}

NEGATIVE = {
    "bad",
    "terrible",
    "hate",
    "awful",
    "poor",
    "worst",
    "sad",
    "disappointed",
}


def detect(text: str):

    t = text.lower()

    pos = sum(word in t for word in POSITIVE)
    neg = sum(word in t for word in NEGATIVE)

    if pos > neg:
        return "Positive"

    if neg > pos:
        return "Negative"

    return None