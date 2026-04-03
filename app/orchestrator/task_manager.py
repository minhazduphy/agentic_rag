from app.agents.analyst.agent import AnalystAgent
from app.agents.researcher.agent import ResearcherAgent
from app.agents.writer.agent import WriterAgent
from app.domain.services.answer_service import AnswerService
from app.memory.episodic_memory import EpisodicMemory
from app.memory.session_memory import SessionMemory
from app.orchestrator.planner import Planner
from app.orchestrator.router import Router
from app.orchestrator.state import TaskState
from app.utils.guards import ResponseGuard
from app.utils.logging import get_logger
from app.workflows.report_workflow import ReportWorkflow
from app.workflows.research_workflow import ResearchWorkflow

logger = get_logger(__name__)


class TaskManager:
    def __init__(self) -> None:
        self.router = Router()
        self.planner = Planner()
        self.session_memory = SessionMemory()
        self.episodic_memory = EpisodicMemory()
        self.researcher = ResearcherAgent()
        self.analyst = AnalystAgent()
        self.writer = WriterAgent()
        self.research_workflow = ResearchWorkflow(self.researcher, self.analyst)
        self.report_workflow = ReportWorkflow(self.writer)
        self.answer_service = AnswerService()
        self.guard = ResponseGuard()

    def run_question(self, question: str, session_id: str, top_k: int = 4, use_workflow: bool = True) -> dict:
        state = TaskState(session_id=session_id, user_query=question)
        state.task_type = self.router.classify(question)
        state.plan = self.planner.build_plan(state)
        state.current_agent = self.router.choose_first_agent(state)
        state.status = "running"
        self.session_memory.save_state(state)

        logger.info("Running session=%s plan=%s", state.session_id, state.plan)

        if use_workflow:
            state = self.research_workflow.run(state, top_k=top_k)
        else:
            state = self.researcher.run(state, top_k=top_k)
            state = self.analyst.run(state, top_k=top_k)

        state = self.report_workflow.run(state)
        self.guard.validate_final_state(state)
        state.final_answer = self.answer_service.postprocess_answer(state.final_answer or "")
        state.status = "completed"

        self.session_memory.save_state(state)
        self.episodic_memory.record(state)

        citations = []
        if state.intermediate_outputs:
            citations = state.intermediate_outputs[-1].citations

        return {
            "session_id": state.session_id,
            "answer": state.final_answer or "",
            "citations": citations,
            "plan": state.plan,
            "retrieved_chunks": len(state.retrieved_context),
            "evidence_score": round(state.evidence_score, 4),
            "debug": {
                "warnings": state.warnings,
                "errors": state.errors,
                "agents": [item.agent_name for item in state.intermediate_outputs],
            },
        }
