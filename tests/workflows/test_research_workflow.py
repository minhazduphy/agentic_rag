from app.agents.analyst.agent import AnalystAgent
from app.agents.researcher.agent import ResearcherAgent
from app.orchestrator.state import TaskState
from app.workflows.research_workflow import ResearchWorkflow


def test_research_workflow_runs() -> None:
    wf = ResearchWorkflow(ResearcherAgent(), AnalystAgent())
    state = TaskState(user_query="How does retrieval work?")
    out = wf.run(state, top_k=2)
    assert out.current_agent == "analyst"
    assert out.evidence_score >= 0
