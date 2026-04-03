from app.agents.base import BaseAgent
from app.agents.researcher.prompt import build_research_prompt
from app.agents.researcher.schema import ResearchOutput
from app.agents.researcher.tools import ResearcherToolbox
from app.api.schemas import Citation
from app.orchestrator.state import AgentResult, RetrievedChunk, TaskState


class ResearcherAgent(BaseAgent):
    name = "researcher"

    def __init__(self) -> None:
        super().__init__()
        self.toolbox = ResearcherToolbox()

    def run(self, state: TaskState, **kwargs) -> TaskState:
        top_k = kwargs.get("top_k", 4)
        raw_chunks = self.toolbox.retrieval.search(state.user_query, top_k=top_k)
        state.retrieved_context = [
            RetrievedChunk(
                source_id=item["source_id"],
                text=item["text"],
                score=item["score"],
                metadata=item.get("metadata", {}),
            )
            for item in raw_chunks
        ]
        citations = [
            Citation(source_id=item.source_id, score=item.score, excerpt=item.text[:160])
            for item in state.retrieved_context
        ]
        prompt = build_research_prompt(state.user_query, [item.text for item in state.retrieved_context])
        content = self.llm.generate(prompt)
        findings = [chunk.text.split(".")[0].strip() for chunk in state.retrieved_context[:3] if chunk.text.strip()]
        parsed = ResearchOutput(summary=content, findings=findings, confidence=min(1.0, 0.4 + 0.1 * len(findings)))
        state.findings.extend(parsed.findings)
        state.tool_results["retrieval_hits"] = len(state.retrieved_context)
        return self.append_result(
            state,
            AgentResult(
                agent_name=self.name,
                content=parsed.summary,
                confidence=parsed.confidence,
                citations=citations,
                structured_data={"findings": parsed.findings},
            ),
        )
