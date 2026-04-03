from app.agents.researcher.agent import ResearcherAgent
from app.orchestrator.state import TaskState


def test_researcher_returns_context() -> None:
    agent = ResearcherAgent()
    state = TaskState(user_query="What does the system do?")
    out = agent.run(state, top_k=2)
    assert out.current_agent == "researcher"
    assert isinstance(out.retrieved_context, list)
