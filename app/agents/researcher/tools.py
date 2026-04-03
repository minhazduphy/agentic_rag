from app.tools.file_reader import KnowledgeFileReader
from app.tools.web_search import LocalRetrievalTool


class ResearcherToolbox:
    def __init__(self) -> None:
        self.file_reader = KnowledgeFileReader()
        self.retrieval = LocalRetrievalTool()

    def list_sources(self) -> list[str]:
        return self.file_reader.list_source_ids()
