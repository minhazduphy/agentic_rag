from app.tools.calculator import score_ratio


class AnalystToolbox:
    @staticmethod
    def compute_evidence_score(found_count: int, requested_count: int) -> float:
        return score_ratio(found_count, max(requested_count, 1))
