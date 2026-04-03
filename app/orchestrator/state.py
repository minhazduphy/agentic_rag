from typing import Literal
from uuid import uuid4

from pydantic import BaseModel, Field

from app.api.schemas import Citation


class RetrievedChunk(BaseModel):
    source_id: str
    text: str
    score: float
    metadata: dict[str, str] = Field(default_factory=dict)


class AgentResult(BaseModel):
    agent_name: str
    content: str
    confidence: float = Field(default=0.5, ge=0.0, le=1.0)
    citations: list[Citation] = Field(default_factory=list)
    structured_data: dict = Field(default_factory=dict)


class TaskState(BaseModel):
    session_id: str = Field(default_factory=lambda: str(uuid4()))
    user_query: str
    task_type: Literal["rag_question", "unsupported"] = "rag_question"
    plan: list[str] = Field(default_factory=list)
    current_agent: str | None = None
    current_step: str | None = None
    retrieved_context: list[RetrievedChunk] = Field(default_factory=list)
    findings: list[str] = Field(default_factory=list)
    tool_results: dict = Field(default_factory=dict)
    intermediate_outputs: list[AgentResult] = Field(default_factory=list)
    final_answer: str | None = None
    warnings: list[str] = Field(default_factory=list)
    errors: list[str] = Field(default_factory=list)
    status: Literal["pending", "running", "completed", "failed"] = "pending"
    evidence_score: float = 0.0
