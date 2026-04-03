from app.orchestrator.router import Router
from app.orchestrator.state import TaskState


def test_router_classify() -> None:
    router = Router()
    assert router.classify("hello") == "rag_question"


def test_choose_first_agent() -> None:
    router = Router()
    state = TaskState(user_query="test")
    assert router.choose_first_agent(state) == "researcher"
