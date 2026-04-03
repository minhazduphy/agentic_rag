from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str = Field(..., min_length=3, description="User question to answer.")
    session_id: str = Field(default_factory=lambda: str(uuid4()))
    top_k: int = Field(default=4, ge=1, le=8)
    use_workflow: bool = Field(default=True)


class Citation(BaseModel):
    source_id: str
    score: float
    excerpt: str


class AskResponse(BaseModel):
    session_id: str
    answer: str
    citations: list[Citation]
    plan: list[str]
    retrieved_chunks: int
    evidence_score: float
    debug: dict[str, Any] = Field(default_factory=dict)


class ErrorResponse(BaseModel):
    detail: str
