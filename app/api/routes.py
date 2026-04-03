from fastapi import APIRouter, HTTPException

from app.api.schemas import AskRequest, AskResponse, ErrorResponse
from app.orchestrator.task_manager import TaskManager
from app.utils.logging import get_logger

router = APIRouter()
logger = get_logger(__name__)
task_manager = TaskManager()


@router.post("/ask", response_model=AskResponse, responses={500: {"model": ErrorResponse}})
async def ask_question(payload: AskRequest) -> AskResponse:
    try:
        logger.info("Received question=%s session_id=%s", payload.question, payload.session_id)
        result = task_manager.run_question(
            question=payload.question,
            session_id=payload.session_id,
            top_k=payload.top_k,
            use_workflow=payload.use_workflow,
        )
        return AskResponse(**result)
    except Exception as exc:  # pragma: no cover
        logger.exception("Request failed")
        raise HTTPException(status_code=500, detail=str(exc)) from exc
