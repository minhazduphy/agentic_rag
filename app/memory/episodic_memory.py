from app.orchestrator.state import TaskState


class EpisodicMemory:
    _events: list[dict] = []

    def record(self, state: TaskState) -> None:
        self._events.append(
            {
                "session_id": state.session_id,
                "query": state.user_query,
                "status": state.status,
                "evidence_score": state.evidence_score,
                "agents": [result.agent_name for result in state.intermediate_outputs],
            }
        )

    def all(self) -> list[dict]:
        return list(self._events)
