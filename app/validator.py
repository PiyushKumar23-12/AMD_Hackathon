import re


def clean_response(text):

    if text is None:
        return ""

    text = text.strip()

    text = re.sub(
        r"^```[a-zA-Z]*",
        "",
        text,
    )

    text = text.replace("```", "")

    return text.strip()