# Agentic RAG Application

A production-shaped, fully wired **agentic retrieval-augmented generation** project using FastAPI, Pydantic, typed orchestration state, reusable tools, local retrieval, and multi-agent routing.

## What this app does

This system answers questions over a local knowledge base by running a controlled multi-agent flow:

1. API receives a question
2. Orchestrator classifies and plans the task
3. Researcher agent retrieves relevant chunks
4. Analyst agent scores evidence quality and gaps
5. Writer agent drafts a cited answer
6. Guardrails validate the response
7. Evaluation hooks measure quality

## Features

- FastAPI API with typed request/response models
- Local RAG over files in `data/knowledge/`
- Agentic flow with researcher, analyst, and writer agents
- Structured outputs everywhere
- Reusable tools for retrieval, file loading, and calculation
- In-memory session memory plus local vector-style retrieval
- Test suite covering units, agents, workflows, and integration
- Scripts for local run, evaluation, and memory seeding

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
python scripts/seed_memory.py
uvicorn app.main:app --reload
```

Then call:

```bash
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"What are the main controls in this project?","top_k":4}'
```

## Default behavior

This repo is safe to run locally without external LLM access.

- If `OPENAI_API_KEY` is absent, the system uses a deterministic local fallback model.
- Retrieval uses a simple local embedding-style implementation based on token frequency.
- The app remains functional for demos, tests, and architecture review.
