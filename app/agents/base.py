from abc import ABC, abstractmethod

from app.models.llm_client import LLMClient
from app.orchestrator.state import AgentResult, TaskState
from app.utils.logging import get_logger

logger = get_logger(__name__)


class BaseAgent(ABC):
    name = "base"

    def __init__(self) -> None:
        self.llm = LLMClient()

    @abstractmethod
    def run(self, state: TaskState, **kwargs) -> TaskState:
        raise NotImplementedError

    def append_result(self, state: TaskState, result: AgentResult) -> TaskState:
        logger.info("Agent=%s confidence=%.2f", result.agent_name, result.confidence)
        state.intermediate_outputs.append(result)
        state.current_agent = result.agent_name
        return state
