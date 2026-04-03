from app.evaluation.metrics import compute_metrics
from app.orchestrator.task_manager import TaskManager


class BenchmarkRunner:
    def __init__(self) -> None:
        self.manager = TaskManager()

    def run_cases(self, cases: list[dict]) -> list[dict]:
        results = []
        for idx, case in enumerate(cases):
            out = self.manager.run_question(case["question"], session_id=f"bench-{idx}", top_k=case.get("top_k", 4))
            results.append({"case": case, "result": out, "metrics": compute_metrics(case, out)})
        return results
