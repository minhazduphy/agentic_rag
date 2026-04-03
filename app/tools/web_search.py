import math
import re
from collections import Counter

from app.tools.file_reader import KnowledgeFileReader

_TOKEN_RE = re.compile(r"[A-Za-z0-9_]+")


def _tokenize(text: str) -> list[str]:
    return [t.lower() for t in _TOKEN_RE.findall(text)]


def _vectorize(text: str) -> Counter:
    return Counter(_tokenize(text))


def _cosine_similarity(a: Counter, b: Counter) -> float:
    if not a or not b:
        return 0.0
    common = set(a) & set(b)
    numerator = sum(a[t] * b[t] for t in common)
    a_norm = math.sqrt(sum(v * v for v in a.values()))
    b_norm = math.sqrt(sum(v * v for v in b.values()))
    if not a_norm or not b_norm:
        return 0.0
    return numerator / (a_norm * b_norm)


class LocalRetrievalTool:
    """Local retrieval over .txt files using chunking and cosine similarity."""

    def __init__(self, chunk_size: int = 350) -> None:
        self.reader = KnowledgeFileReader()
        self.chunk_size = chunk_size

    def _chunk_text(self, source_id: str, text: str) -> list[dict]:
        text = " ".join(text.split())
        chunks = []
        start = 0
        idx = 0
        while start < len(text):
            chunk = text[start : start + self.chunk_size]
            chunks.append(
                {
                    "source_id": f"{source_id}#chunk{idx}",
                    "text": chunk,
                    "metadata": {"parent_source": source_id},
                }
            )
            start += self.chunk_size
            idx += 1
        return chunks

    def search(self, query: str, top_k: int = 4) -> list[dict]:
        docs = self.reader.load_documents()
        chunks = []
        for doc in docs:
            chunks.extend(self._chunk_text(doc["source_id"], doc["text"]))
        qv = _vectorize(query)
        scored = []
        for chunk in chunks:
            score = _cosine_similarity(qv, _vectorize(chunk["text"]))
            if score > 0:
                scored.append({**chunk, "score": score})
        scored.sort(key=lambda x: x["score"], reverse=True)
        return scored[:top_k]
