import json
from pathlib import Path

from app.evaluation.benchmarks import BenchmarkRunner


if __name__ == "__main__":
    cases = json.loads(Path("app/evaluation/test_cases.json").read_text(encoding="utf-8"))
    results = BenchmarkRunner().run_cases(cases)
    print(json.dumps(results, indent=2))
