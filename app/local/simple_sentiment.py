import re

POSITIVE = {
    "good", "great", "excellent", "awesome", "amazing",
    "love", "loved", "like", "liked", "fantastic",
    "happy", "wonderful", "perfect", "best",
    "positive", "brilliant", "nice", "superb",
    "beautiful", "outstanding", "satisfied",
    "recommend", "recommended", "success",
    "win", "fast", "smooth", "easy",
    "comfortable", "clean", "happier",
    "recommending", "perfectly", "works",
    "working"
}

NEGATIVE = {
    "bad", "terrible", "awful", "hate", "hated",
    "poor", "worst", "boring", "sad",
    "negative", "horrible", "disappointing",
    "useless", "waste", "pathetic",
    "failure", "bug", "broken", "slow",
    "angry", "frustrated", "crash", "crashed",
    "crashes", "freezing", "scratches",
    "error", "errors", "issue", "issues",
    "regret", "drain", "drains", "draining",
    "lag", "lags", "laggy", "overheat",
    "overheats", "unresponsive"
}

NEGATIONS = {
    "not", "no", "never", "don't", "didn't",
    "isn't", "wasn't", "can't", "couldn't",
    "hardly"
}

INTENSIFIERS = {
    "very": 2,
    "really": 2,
    "extremely": 3,
    "absolutely": 3,
    "totally": 3,
    "quite": 2,
    "too": 2,
    "highly": 2,
}

PHRASES = {
    "highly recommend": "Positive",
    "would recommend": "Positive",
    "works perfectly": "Positive",
    "works great": "Positive",
    "love it": "Positive",
    "worth every penny": "Positive",

    "would not buy again": "Negative",
    "would not buy this again": "Negative",
    "wouldn't buy this again": "Negative",
    "not buy again": "Negative",
    "couldn't be worse": "Negative",
    "waste of money": "Negative",
    "poor quality": "Negative",
    "not worth": "Negative",
    "would not recommend": "Negative",
    "does not work": "Negative",
    "doesn't work": "Negative",

    "couldn't be happier": "Positive",
    "could not be happier": "Positive",
}

POS_EMOJIS = {
    "😀", "😃", "😄", "😁", "😊", "😍",
    "❤️", "❤", "👍", "🎉", "🥳", "🤩"
}

NEG_EMOJIS = {
    "😢", "😭", "😞", "😡", "👎",
    "💔", "☹", "😠", "🤮"
}


def score_words(words):
    score = 0

    for i, word in enumerate(words):
        multiplier = 1

        if i > 0 and words[i - 1] in INTENSIFIERS:
            multiplier = INTENSIFIERS[words[i - 1]]

        negated = False
        for j in range(max(0, i - 3), i):
            if words[j] in NEGATIONS:
                negated = True
                break

        if word in POSITIVE:
            score += -multiplier if negated else multiplier

        elif word in NEGATIVE:
            score += multiplier if negated else -multiplier

    return score


def classify_sentiment(text: str):
    original = text
    text = text.lower()

    for phrase, sentiment in PHRASES.items():
        if phrase in text:
            return sentiment

    m = re.search(r"(\d(?:\.\d+)?)\s*/\s*5", text)
    if m:
        rating = float(m.group(1))

        if rating >= 4:
            return "Positive"

        if rating <= 2:
            return "Negative"

        return "Neutral"

    for c in original:
        if c in POS_EMOJIS:
            return "Positive"
        if c in NEG_EMOJIS:
            return "Negative"

    words = re.findall(r"\b[\w']+\b", text)

    score = None

    for sep in (" but ", " however ", " although ", " though ", " yet "):
        if sep in text:
            left, right = text.split(sep, 1)

            left_score = score_words(re.findall(r"\b[\w']+\b", left))
            right_score = score_words(re.findall(r"\b[\w']+\b", right))

            if left_score * right_score < 0:
                return None

            score = right_score if right_score != 0 else left_score
            break

    if score is None:
        score = score_words(words)

    if score >= 2:
        return "Positive"

    if score <= -2:
        return "Negative"

    return None