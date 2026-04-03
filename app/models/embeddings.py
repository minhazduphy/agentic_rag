import re
from collections import Counter

_TOKEN_RE = re.compile(r"[A-Za-z0-9_]+")


def embed_text(text: str) -> Counter:
    return Counter(t.lower() for t in _TOKEN_RE.findall(text))
