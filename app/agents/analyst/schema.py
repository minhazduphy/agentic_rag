from pydantic import BaseModel, Field


class AnalysisOutput(BaseModel):
    analysis: str
    evidence_score: float = 0.0
    assumptions: list[str] = Field(default_factory=list)
