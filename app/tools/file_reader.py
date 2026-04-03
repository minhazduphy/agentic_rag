from pathlib import Path

from app.utils.config import get_settings


class KnowledgeFileReader:
    def __init__(self) -> None:
        self.knowledge_dir = Path(get_settings().knowledge_dir)

    def list_source_ids(self) -> list[str]:
        if not self.knowledge_dir.exists():
            return []
        return sorted([path.stem for path in self.knowledge_dir.glob("*.txt")])

    def load_documents(self) -> list[dict]:
        docs = []
        if not self.knowledge_dir.exists():
            return docs
        for path in sorted(self.knowledge_dir.glob("*.txt")):
            docs.append({"source_id": path.stem, "text": path.read_text(encoding="utf-8")})
        return docs
