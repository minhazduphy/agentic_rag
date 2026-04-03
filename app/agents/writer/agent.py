from app.agents.base import BaseAgent
from app.agents.writer.prompt import build_writer_prompt
from app.agents.writer.schema import WriterOutput
from app.agents.writer.tools import WriterToolbox
from app.orchestrator.state import AgentResult, TaskState


class WriterAgent(BaseAgent):
    name = "writer"

    def __init__(self) -> None:
        super().__init__()
        self.toolbox = WriterToolbox()

    def run(self, state: TaskState, **kwargs) -> TaskState:
        research = next((r for r in state.intermediate_outputs if r.agent_name == "researcher"), None)
        analysis = next((r for r in state.intermediate_outputs if r.agent_name == "analyst"), None)
        citation_strings = []
        citations = research.citations if research else []
        for item in citations:
            ref = self.toolbox.format_reference(item.source_id, item.score)
            citation_strings.append(ref.data["reference"])
        prompt = build_writer_prompt(
            question=state.user_query,
            research_summary=research.content if research else "",
            analysis=analysis.content if analysis else "",
            citations=citation_strings,
        )
        content = self.llm.generate(prompt)
        if citations:
            content += "\n\nSources: " + "; ".join(citation_strings[:4])
        parsed = WriterOutput(
            answer=content,
            citations_used=citation_strings,
            confidence=min(1.0, max(state.evidence_score, 0.4)),
        )
        state.final_answer = parsed.answer
        return self.append_result(
            state,
            AgentResult(
                agent_name=self.name,
                content=parsed.answer,
                confidence=parsed.confidence,
                citations=citations,
                structured_data={"citations_used": parsed.citations_used},
            ),
        )
