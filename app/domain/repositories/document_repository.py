from app.domain.entities.document import Document
from app.tools.file_reader import KnowledgeFileReader


class DocumentRepository:
    def __init__(self) -> None:
        self.reader = KnowledgeFileReader()

    def list_documents(self) -> list[Document]:
        return [Document(**item) for item in self.reader.load_documents()]
