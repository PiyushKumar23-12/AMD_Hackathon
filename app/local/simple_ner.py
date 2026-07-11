import re
import spacy

nlp = spacy.load(
    "en_core_web_sm",
    disable=[
        "parser",
        "tagger",
        "lemmatizer",
        "textcat",
        "attribute_ruler",
    ],
)

EMAIL = re.compile(
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)

PHONE = re.compile(
    r"(?:\+?\d{1,3}[-.\s]?)?(?:\(?\d{2,5}\)?[-.\s]?)?\d{3,5}[-.\s]?\d{4}"
)

URL = re.compile(
    r"https?://[^\s]+|www\.[^\s]+"
)

MONEY = re.compile(
    r"(?:₹|\$|€|£)\s?\d+(?:,\d{3})*(?:\.\d+)?"
)

PERCENT = re.compile(
    r"\d+(?:\.\d+)?%"
)


KNOWN_ORGS = {
    "Microsoft",
    "Google",
    "Apple",
    "Amazon",
    "Meta",
    "OpenAI",
    "SpaceX",
    "Tesla",
    "AMD",
    "NVIDIA",
    "Intel",
    "IBM",
    "Oracle",
    "Cisco",
    "Netflix",
    "Adobe",
    "GitHub",
    "GitLab",
    "Fireworks AI",
    "ROCm",
    "PyTorch",
    "TensorFlow",
    "Infosys",
    "TCS",
    "Wipro",
    "Accenture",
    "Deloitte",
    "EY",
    "KPMG",
    "PwC",
}

# -----------------------------
# Main
# -----------------------------

def extract_entities(text: str):

    result = {
        "persons": [],
        "organizations": [],
        "locations": [],
        "dates": [],
        "emails": [],
        "phones": [],
        "urls": [],
        "money": [],
        "percentages": [],
    }

    # -----------------------------
    # Regex Extraction
    # -----------------------------

    result["emails"] = EMAIL.findall(text)
    result["phones"] = PHONE.findall(text)
    result["urls"] = URL.findall(text)
    result["money"] = MONEY.findall(text)
    result["percentages"] = PERCENT.findall(text)

    # -----------------------------
    # spaCy Extraction
    # -----------------------------

    doc = nlp(text)

    for ent in doc.ents:

        if ent.label_ == "PERSON":
            result["persons"].append(ent.text)

        elif ent.label_ == "ORG":
            result["organizations"].append(ent.text)

        elif ent.label_ in ("GPE", "LOC"):
            result["locations"].append(ent.text)

        elif ent.label_ == "DATE":
            result["dates"].append(ent.text)

        # MONEY and PERCENT intentionally ignored.
        # Regex handles them more accurately.

    # -----------------------------
    # Dictionary Enhancement
    # -----------------------------

    lower = text.lower()

    for org in KNOWN_ORGS:
        if org.lower() in lower:
            result["organizations"].append(org)

    # -----------------------------
    # Remove duplicates (preserve order)
    # -----------------------------

    for key in result:
        result[key] = list(dict.fromkeys(result[key]))

    return result