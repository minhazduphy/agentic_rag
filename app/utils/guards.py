from app.orchestrator.state import TaskState


class ResponseGuard:
    def validate_final_state(self, state: TaskState) -> None:
        if not state.final_answer:
            raise ValueError("Final answer is empty.")
        if state.task_type == "rag_question" and not state.retrieved_context:
            state.warnings.append("No retrieval hits found; answer may be weak.")
