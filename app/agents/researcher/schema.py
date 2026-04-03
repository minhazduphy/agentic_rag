from pydantic import BaseModel, Field


class ResearchOutput(BaseModel):
    summary: str
    findings: list[str] = Field(default_factory=list)
    confidence: float = 0.5
