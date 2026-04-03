from app.agents.analyst.agent import AnalystAgent
from app.agents.researcher.agent import ResearcherAgent
from app.orchestrator.state import TaskState


class ResearchWorkflow:
    def __init__(self, researcher: ResearcherAgent, analyst: AnalystAgent) -> None:
        self.researcher = researcher
        self.analyst = analyst

    def run(self, state: TaskState, top_k: int = 4) -> TaskState:
        state.current_step = "research"
        state = self.researcher.run(state, top_k=top_k)
        state.current_step = "analysis"
        state = self.analyst.run(state, top_k=top_k)
        return state
