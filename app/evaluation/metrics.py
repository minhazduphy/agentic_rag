def compute_metrics(case: dict, result: dict) -> dict:
    answer = result.get("answer", "").lower()
    must_contain_any = [item.lower() for item in case.get("must_contain_any", [])]
    keyword_hit = any(word in answer for word in must_contain_any) if must_contain_any else True
    has_citations = len(result.get("citations", [])) > 0
    return {
        "keyword_hit": keyword_hit,
        "has_citations": has_citations,
        "retrieved_chunks": result.get("retrieved_chunks", 0),
        "evidence_score": result.get("evidence_score", 0.0),
    }
