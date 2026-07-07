import hashlib


def hash_prompt(prompt: str) -> str:
    return hashlib.md5(prompt.encode()).hexdigest()