Yes. Here is the **end-to-end workflow** of your project, from the moment the app starts to the moment the answer is returned.

---

# 1. Application startup

When you run:

```bash
uvicorn app.main:app --reload
```

or debug the app, Python starts with:

```python
app/main.py
```

## What happens there

`main.py` does these things:

* loads settings from `app/utils/config.py`
* configures logging from `app/utils/logging.py`
* creates the FastAPI app
* registers the API routes from `app/api/routes.py`
* exposes `/health`

So this file is basically the **entrypoint of the whole application**.

---

# 2. User sends a request

You send a POST request to:

```bash
POST /ask
```

This goes to:

```python
app/api/routes.py
```

## What happens there

The route function:

```python
ask_question(payload: AskRequest)
```

receives the JSON body and validates it using:

```python
app/api/schemas.py
```

The request schema expects:

* `question`
* `session_id`
* `top_k`
* `use_workflow`

Once validated, the route hands the request to:

```python
TaskManager.run_question(...)
```

So the API layer does **validation + handoff**. It does not do orchestration itself.

---

# 3. TaskManager becomes the central controller

This is the real center of the application:

```python
app/orchestrator/task_manager.py
```

This file coordinates everything.

## Inside `TaskManager.run_question()`

### Step 1: create shared state

A `TaskState` object is created from:

```python
app/orchestrator/state.py
```

This state holds everything about the current run, including:

* user query
* task type
* plan
* current agent
* retrieved chunks
* findings
* intermediate outputs
* final answer
* warnings/errors
* evidence score

This is critical:
The agents do not directly talk to each other.
They communicate through this shared `state`.

---

# 4. Router classifies the task

Still inside `TaskManager`, this line runs:

```python
self.router.classify(question)
```

from:

```python
app/orchestrator/router.py
```

## What it does

Right now the router is simple:

* if question exists → classify as `rag_question`
* otherwise → `unsupported`

Then it decides the first agent:

* `rag_question` → `researcher`

So the router is deciding:

> what kind of task this is and who should start

---

# 5. Planner creates execution plan

Next this runs:

```python
self.planner.build_plan(state)
```

from:

```python
app/orchestrator/planner.py
```

## What it does

For a RAG question, it builds a plan like:

1. retrieve relevant knowledge chunks
2. analyze evidence strength and gaps
3. draft a concise cited answer
4. validate the final response

This plan is stored inside `state.plan`.

Important:
The planner here is deterministic, not LLM-driven.
That is good for control.

---

# 6. Session memory stores the initial state

Then:

```python
self.session_memory.save_state(state)
```

from:

```python
app/memory/session_memory.py
```

## What it does

It stores the current run state in memory by `session_id`.

This gives you short-term memory for the current task execution.

---

# 7. Research workflow starts

If `use_workflow=True`, TaskManager runs:

```python
self.research_workflow.run(state, top_k=top_k)
```

from:

```python
app/workflows/research_workflow.py
```

## What this workflow does

It runs:

1. Researcher agent
2. Analyst agent

in sequence.

So this workflow is a predefined execution path for the research phase.

---

# 8. Researcher agent runs

Now execution goes to:

```python
app/agents/researcher/agent.py
```

## What the Researcher does

The Researcher’s job is:

* retrieve relevant chunks
* summarize evidence
* extract findings
* produce citations

### Step A: call retrieval tool

It uses:

```python
ResearcherToolbox
```

from:

```python
app/agents/researcher/tools.py
```

which uses:

```python
LocalRetrievalTool
```

from:

```python
app/tools/web_search.py
```

Despite the filename, this is not real web search.
It is a **local retrieval engine over your text files**.

---

# 9. Local retrieval happens

Inside:

```python
app/tools/web_search.py
```

the retrieval process is:

## Step A: load local documents

It reads `.txt` files from:

```bash
data/knowledge/
```

using:

```python
app/tools/file_reader.py
```

## Step B: chunk documents

Each document is split into smaller text chunks.

## Step C: tokenize query and chunks

The system tokenizes both the user query and each chunk.

## Step D: score similarity

It computes cosine similarity between query tokens and chunk tokens.

## Step E: rank chunks

The highest-scoring chunks are returned.

That gives you the top-k retrieved chunks.

These are then converted into structured `RetrievedChunk` objects and saved into:

```python
state.retrieved_context
```

So this is the actual **RAG retrieval step**.

---

# 10. Researcher creates findings and citations

Still in the Researcher agent:

* citations are created from the retrieved chunks
* a research prompt is built from:

  * the question
  * retrieved chunk text

Prompt comes from:

```python
app/agents/researcher/prompt.py
```

Then the agent calls:

```python
self.llm.generate(prompt)
```

from:

```python
app/models/llm_client.py
```

## Important truth

This is not a real external LLM yet.

Right now `llm_client.py` is a deterministic local fallback that returns simple generated text based on prompt content.

So the system architecture is real, but the model layer is still a stub/fallback.

Then the Researcher:

* extracts findings
* sets retrieval hit count
* appends an `AgentResult` into `state.intermediate_outputs`

At this point, state now contains:

* retrieved chunks
* research summary
* findings
* citations

---

# 11. Analyst agent runs

Next the workflow goes to:

```python
app/agents/analyst/agent.py
```

## What the Analyst does

Its job is to judge the quality of the evidence.

It takes:

* findings from researcher
* retrieved chunk count

Then it computes an evidence score using:

```python
app/agents/analyst/tools.py
```

which calls:

```python
app/tools/calculator.py
```

The score is basically based on how many chunks were retrieved relative to the requested `top_k`.

Then it builds an analysis prompt from:

```python
app/agents/analyst/prompt.py
```

and calls the same `llm_client`.

## What the Analyst outputs

It stores:

* evidence score
* analysis text
* assumptions/warnings if evidence is weak

These are written back into the shared `state`.

So after Analyst, the system knows:

> not just what was found, but how confident it should be in using it

---

# 12. Report workflow starts

After research workflow completes, TaskManager runs:

```python
self.report_workflow.run(state)
```

from:

```python
app/workflows/report_workflow.py
```

This workflow is simple:

* it sends the state to the Writer agent

---

# 13. Writer agent runs

Execution goes to:

```python
app/agents/writer/agent.py
```

## What the Writer does

The Writer gathers prior outputs from `state.intermediate_outputs`:

* Researcher result
* Analyst result

Then it builds citation strings from the Researcher citations.

Then it builds a writing prompt from:

```python
app/agents/writer/prompt.py
```

This prompt includes:

* user question
* research summary
* analysis
* citation references

Then it calls the model client again.

## What it returns

The Writer creates:

* final answer
* citations used
* confidence

and stores the final answer into:

```python
state.final_answer
```

At this point the answer exists, but it has not yet been validated.

---

# 14. Guard validates the final state

Back in TaskManager, after Writer finishes, this runs:

```python
self.guard.validate_final_state(state)
```

from:

```python
app/utils/guards.py
```

## What it checks

Currently it checks:

* if final answer is empty → raise error
* if task was RAG but no retrieval hits exist → add warning

This is your guardrail layer.

It is very lightweight now, but architecturally it is important because this is where safety/quality control should live.

---

# 15. Answer post-processing

Then:

```python
self.answer_service.postprocess_answer(...)
```

from:

```python
app/domain/services/answer_service.py
```

## What it does

It lightly cleans formatting and adjusts source formatting.

This is domain/service-level polish after generation.

---

# 16. Final state is saved

Then TaskManager stores:

* final session state in `SessionMemory`
* execution summary in `EpisodicMemory`

Files involved:

```python
app/memory/session_memory.py
app/memory/episodic_memory.py
```

## Difference

* `SessionMemory` = current session state
* `EpisodicMemory` = execution history/events

This separation is good architecture.

---

# 17. Response object is built

Finally, TaskManager returns a dictionary containing:

* `session_id`
* `answer`
* `citations`
* `plan`
* `retrieved_chunks`
* `evidence_score`
* `debug`

That goes back to:

```python
app/api/routes.py
```

which converts it into:

```python
AskResponse
```

from:

```python
app/api/schemas.py
```

Then FastAPI sends the JSON response back to the user.

---

# End-to-end flow in one line

Here is the complete path:

```text
main.py
→ routes.py
→ TaskManager
→ Router
→ Planner
→ SessionMemory
→ ResearchWorkflow
→ ResearcherAgent
→ LocalRetrievalTool
→ FileReader / knowledge files
→ Researcher output saved to state
→ AnalystAgent
→ evidence scoring
→ analysis saved to state
→ ReportWorkflow
→ WriterAgent
→ final answer saved to state
→ Guard validation
→ AnswerService cleanup
→ SessionMemory + EpisodicMemory save
→ API response returned
```

---

# Visual mental model

```text
User Request
   ↓
FastAPI Route
   ↓
TaskManager
   ├── Router
   ├── Planner
   ├── Session Memory
   ├── Research Workflow
   │     ├── Researcher Agent
   │     │     └── Retrieval Tool
   │     │            └── Local Knowledge Files
   │     └── Analyst Agent
   ├── Report Workflow
   │     └── Writer Agent
   ├── Guard Validation
   ├── Answer Postprocessing
   └── Episodic Memory
   ↓
JSON Response
```

---

# The core architectural idea

The most important thing to understand is this:

## This is not:

```text
Question → Retrieve → LLM → Answer
```

## This is:

```text
Question
→ Orchestrator
→ Research specialist
→ Analysis specialist
→ Writing specialist
→ Validation
→ Response
```

That is why it is **agentic RAG** instead of basic RAG.

---

# What each major layer is responsible for

## API

Receives request and returns response

## Orchestrator

Controls execution and state

## Agents

Do specialized reasoning

## Tools

Perform deterministic actions

## Memory

Store state and execution history

## Models

Abstract the model calls

## Workflows

Define repeatable execution chains

## Guards

Validate output quality/sanity

## Domain services

Clean and postprocess business output

---

# The weak parts right now

Here is the part you should not romanticize:

This project is structurally strong, but functionally still a starter implementation because:

* `llm_client.py` is a fake deterministic fallback, not a real LLM
* retrieval is local token similarity, not a real vector DB
* routing is very simple
* planning is deterministic, not adaptive
* guards are minimal
* memory is in-memory only

So the architecture is solid for learning, but the intelligence layer is still intentionally lightweight.

That is fine for an MVP.

---

# If you want to trace it in debugger

Put breakpoints in this exact order:

1. `app/api/routes.py`
2. `app/orchestrator/task_manager.py`
3. `app/orchestrator/router.py`
4. `app/orchestrator/planner.py`
5. `app/workflows/research_workflow.py`
6. `app/agents/researcher/agent.py`
7. `app/tools/web_search.py`
8. `app/agents/analyst/agent.py`
9. `app/workflows/report_workflow.py`
10. `app/agents/writer/agent.py`
11. `app/utils/guards.py`

That will show you the whole lifecycle of one question.

