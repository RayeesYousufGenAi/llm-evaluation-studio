"""CLI entrypoint for LLM Evaluation Studio."""

from __future__ import annotations

import argparse
from dataclasses import asdict
import json
from pathlib import Path

from .evaluator import calibrate_against_human, evaluate_sample
from .rubric import EvaluationSample


def load_samples(path: Path) -> list[EvaluationSample]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    return [EvaluationSample(**item) for item in raw]


def run_benchmark(dataset_path: Path, threshold: float = 3.5) -> dict:
    samples = load_samples(dataset_path)
    results = [evaluate_sample(s, pass_threshold=threshold) for s in samples]
    human_pairs = [
        (r.weighted_score, s.human_score)
        for s, r in zip(samples, results)
        if s.human_score is not None
    ]
    calibration = calibrate_against_human(human_pairs) if human_pairs else None
    passed_count = sum(1 for r in results if r.passed)
    return {
        "total_samples": len(results),
        "passed": passed_count,
        "failed": len(results) - passed_count,
        "pass_rate": round(passed_count / len(results), 4) if results else 0.0,
        "calibration": calibration,
        "results": [asdict(r) for r in results],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run rubric-based LLM evaluation benchmark.")
    parser.add_argument("--dataset", type=Path, default=Path("data/sample_eval_dataset.json"))
    parser.add_argument("--threshold", type=float, default=3.5)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args(argv)

    report = run_benchmark(args.dataset, threshold=args.threshold)
    text = json.dumps(report, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
