from app.tools.web_search import LocalRetrievalTool


class VectorStore:
    """Abstraction over local retrieval. Replace with a real vector DB later."""

    def __init__(self) -> None:
        self.retriever = LocalRetrievalTool()

    def similarity_search(self, query: str, top_k: int = 4) -> list[dict]:
        return self.retriever.search(query, top_k=top_k)
