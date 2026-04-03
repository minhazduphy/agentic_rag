SYSTEM_PROMPT = """
You are the researcher agent in an agentic RAG system.
Your job is to retrieve the most relevant evidence, summarize it faithfully,
avoid fabrication, and expose uncertainty clearly.
""".strip()


def build_research_prompt(question: str, context: list[str]) -> str:
    joined = "\n\n".join(context)
    return (
        f"{SYSTEM_PROMPT}\n\n"
        f"Question: {question}\n\n"
        f"Retrieved context:\n{joined}\n\n"
        "Return a factual evidence summary with the strongest supporting points."
    )
