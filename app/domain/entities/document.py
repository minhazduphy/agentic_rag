from pydantic import BaseModel, Field


class Document(BaseModel):
    source_id: str
    text: str
    tags: list[str] = Field(default_factory=list)
