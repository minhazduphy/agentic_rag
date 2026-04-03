from app.orchestrator.state import TaskState


def summarize_state(state: TaskState) -> str:
    findings = "; ".join(state.findings[:3]) if state.findings else "no findings"
    return (
        f"session={state.session_id} status={state.status} "
        f"evidence={state.evidence_score:.2f} findings={findings}"
    )
