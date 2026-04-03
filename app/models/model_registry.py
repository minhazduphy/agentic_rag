from dataclasses import dataclass


@dataclass
class ModelRegistry:
    planner_model: str = "local-fallback"
    researcher_model: str = "local-fallback"
    analyst_model: str = "local-fallback"
    writer_model: str = "local-fallback"
    embedding_model: str = "local-token-counter"
