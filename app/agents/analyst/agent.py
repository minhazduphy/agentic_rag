from app.agents.analyst.prompt import build_analyst_prompt
from app.agents.analyst.schema import AnalysisOutput
from app.agents.analyst.tools import AnalystToolbox
from app.agents.base import BaseAgent
from app.orchestrator.state import AgentResult, TaskState


class AnalystAgent(BaseAgent):
    name = "analyst"

    def __init__(self) -> None:
        super().__init__()
        self.toolbox = AnalystToolbox()

    def run(self, state: TaskState, **kwargs) -> TaskState:
        findings = state.findings or [chunk.text[:80] for chunk in state.retrieved_context[:3]]
        score = self.toolbox.compute_evidence_score(len(state.retrieved_context), kwargs.get("top_k", len(state.retrieved_context) or 1))
        prompt = build_analyst_prompt(state.user_query, findings, len(state.retrieved_context))
        content = self.llm.generate(prompt)
        assumptions = []
        if score < 0.5:
            assumptions.append("Evidence is sparse; answer should stay conservative.")
        parsed = AnalysisOutput(analysis=content, evidence_score=score, assumptions=assumptions)
        state.evidence_score = parsed.evidence_score
        if assumptions:
            state.warnings.extend(assumptions)
        return self.append_result(
            state,
            AgentResult(
                agent_name=self.name,
                content=parsed.analysis,
                confidence=max(0.3, parsed.evidence_score),
                structured_data={"assumptions": parsed.assumptions},
            ),
        )
