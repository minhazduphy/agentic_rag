from app.utils.config import get_settings


class LLMClient:
    """Deterministic local fallback model."""

    def __init__(self) -> None:
        self.settings = get_settings()

    def generate(self, prompt: str) -> str:
        prompt = " ".join(prompt.split())
        if "evidence quality assessment" in prompt.lower():
            return "The evidence is usable but should be presented conservatively, with gaps stated explicitly."
        if "final answer" in prompt.lower():
            return "Based on the retrieved knowledge, the answer below is grounded in the available local sources."
        return f"Evidence summary: {prompt[:220]}..."
