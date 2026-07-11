
from pathlib import Path

PROMPT_DIR = Path(__file__).parent / "prompts"

_cache = {}


def load_prompt(name: str) -> str:
    if name not in _cache:
        path = PROMPT_DIR / f"{name}.txt"

        with open(path, "r", encoding="utf-8") as f:
            _cache[name] = f.read().strip()

    return _cache[name]