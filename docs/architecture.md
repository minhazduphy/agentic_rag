# Architecture

This application follows a code-first agentic RAG architecture.

## Request path

1. `app/api/routes.py`
2. `app/orchestrator/task_manager.py`
3. `app/workflows/research_workflow.py`
4. `app/agents/researcher/agent.py`
5. `app/agents/analyst/agent.py`
6. `app/workflows/report_workflow.py`
7. `app/agents/writer/agent.py`

## Key controls

- Typed shared state
- Deterministic router and planner
- Constrained tool access
- Guard validation at the end
- Local fallback model for zero-dependency demos
