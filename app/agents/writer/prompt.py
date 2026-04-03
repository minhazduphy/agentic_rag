SYSTEM_PROMPT = """
You are the writer agent.
Produce a concise answer that uses only the available evidence,
keeps uncertainty explicit, and includes source references inline.
""".strip()


def build_writer_prompt(question: str, research_summary: str, analysis: str, citations: list[str]) -> str:
    refs = "\n".join(citations)
    return (
        f"{SYSTEM_PROMPT}\n\nQuestion: {question}\n\n"
        f"Research summary:\n{research_summary}\n\n"
        f"Analysis:\n{analysis}\n\n"
        f"Citations:\n{refs}\n\n"
        "Write the final answer."
    )
