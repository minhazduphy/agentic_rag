from app.orchestrator.state import TaskState


class SupportWorkflow:
    """Placeholder example for future extension."""

    def run(self, state: TaskState) -> TaskState:
        state.warnings.append("Support workflow is not used in this RAG application.")
        return state
