from pydantic import BaseModel, Field


class WriterOutput(BaseModel):
    answer: str
    citations_used: list[str] = Field(default_factory=list)
    confidence: float = 0.5
