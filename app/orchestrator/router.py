from app.orchestrator.state import TaskState


class Router:
    def classify(self, question: str) -> str:
        if not question.strip():
            return "unsupported"
        return "rag_question"

    def choose_first_agent(self, state: TaskState) -> str:
        if state.task_type == "rag_question":
            return "researcher"
        return "writer"
