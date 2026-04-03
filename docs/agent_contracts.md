# Agent Contracts

## Researcher
- Input: user question and top_k
- Output: summary, findings, citations, retrieved chunks
- Tools: local retrieval, knowledge file reader
- Failure mode: no hits -> low-confidence summary

## Analyst
- Input: findings and retrieved chunk count
- Output: evidence assessment and assumptions
- Tools: calculator
- Failure mode: sparse evidence -> warning

## Writer
- Input: research summary, analysis, citations
- Output: final answer
- Tools: reference formatter
- Failure mode: empty answer blocked by guard
