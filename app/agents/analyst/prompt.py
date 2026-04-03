SYSTEM_PROMPT = """
You are the analyst agent.
Evaluate the sufficiency of the retrieved evidence, identify gaps,
and avoid making claims unsupported by context.
""".strip()


def build_analyst_prompt(question: str, findings: list[str], chunk_count: int) -> str:
    bullets = "\n".join(f"- {item}" for item in findings)
    return (
        f"{SYSTEM_PROMPT}\n\nQuestion: {question}\nChunk count: {chunk_count}\n"
        f"Findings:\n{bullets}\n\n"
        "Return an evidence quality assessment and explicit assumptions."
    )
