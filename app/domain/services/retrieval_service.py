from app.domain.repositories.document_repository import DocumentRepository
from app.memory.vector_store import VectorStore


class RetrievalService:
    def __init__(self) -> None:
        self.repository = DocumentRepository()
        self.store = VectorStore()

    def retrieve(self, query: str, top_k: int = 4) -> list[dict]:
        _ = self.repository.list_documents()
        return self.store.similarity_search(query, top_k=top_k)
