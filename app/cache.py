import hashlib

_CACHE = {}


def _key(prompt: str):

    return hashlib.sha256(
        prompt.encode()
    ).hexdigest()


def get(prompt):

    return _CACHE.get(
        _key(prompt)
    )


def put(prompt, answer):

    _CACHE[_key(prompt)] = answer