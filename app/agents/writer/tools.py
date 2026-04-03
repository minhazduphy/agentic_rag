from app.tools.base import ToolResult


class WriterToolbox:
    @staticmethod
    def format_reference(source_id: str, score: float) -> ToolResult:
        return ToolResult(ok=True, data={"reference": f"{source_id} (score={score:.2f})"}, error=None)
