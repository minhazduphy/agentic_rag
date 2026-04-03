from pathlib import Path


KNOWLEDGE_DIR = Path("data/knowledge")
KNOWLEDGE_DIR.mkdir(parents=True, exist_ok=True)

FILES = {
    "architecture.txt": """
This project uses an agentic RAG architecture with typed state, reusable tools,
memory abstractions, and a deterministic orchestration layer. Core controls include
routing, planning, validation, and constrained tool usage.
""".strip(),
    "retrieval.txt": """
Retrieval works by loading local text files, chunking them into smaller passages,
tokenizing the text, and scoring similarity between the query and each chunk.
The highest scoring chunks are returned as evidence for downstream agents.
""".strip(),
    "agents.txt": """
The researcher gathers evidence, the analyst judges evidence quality, and the writer
drafts the final response. The orchestrator enforces execution order and shared state.
""".strip(),
}

for name, content in FILES.items():
    (KNOWLEDGE_DIR / name).write_text(content, encoding="utf-8")

print(f"Seeded {len(FILES)} knowledge files into {KNOWLEDGE_DIR}")
