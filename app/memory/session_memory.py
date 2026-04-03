from app.orchestrator.state import TaskState


class SessionMemory:
    _store: dict[str, TaskState] = {}

    def save_state(self, state: TaskState) -> None:
        self._store[state.session_id] = state.model_copy(deep=True)

    def get_state(self, session_id: str) -> TaskState | None:
        return self._store.get(session_id)
