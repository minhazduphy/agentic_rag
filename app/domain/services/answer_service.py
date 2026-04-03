class AnswerService:
    def postprocess_answer(self, answer: str) -> str:
        cleaned = " ".join(answer.split())
        return cleaned.replace("Sources:", "\n\nSources:")
