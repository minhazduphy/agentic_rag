# Runbooks

## Start the app
1. Install dependencies
2. Run `python scripts/seed_memory.py`
3. Run `python scripts/run_local.py`

## Run tests
`pytest`

## Run evaluation
`python scripts/eval.py`

## Troubleshooting
- Empty retrieval: confirm `data/knowledge/*.txt` exists
- Weak answers: inspect `retrieved_chunks` and `evidence_score`
- Import errors: install package with `pip install -e .`
