from app.orchestrator.state import TaskState


class Planner:
    def build_plan(self, state: TaskState) -> list[str]:
        if state.task_type == "rag_question":
            return [
                "retrieve relevant knowledge chunks",
                "analyze evidence strength and gaps",
                "draft a concise cited answer",
                "validate the final response",
            ]
        return ["draft fallback response"]
