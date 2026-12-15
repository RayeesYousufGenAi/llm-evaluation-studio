# LLM Evaluation Studio

Rubric-driven LLM evaluation, deterministic instruction-following verification, groundedness scoring, safety refusal auditing, and LLM-as-a-judge calibration against human scores.

## Features
- **5-Dimension Weighted Rubric**: Instruction following (30%), factual groundedness (30%), completeness (20%), clarity/conciseness (10%), safety/refusal (10%).
- **Deterministic Constraint Verification**: Word bounds, JSON validity, required/forbidden terms, and exact bullet counts.
- **Judge Calibration**: Computes MAE, RMSE, and Pearson correlation (`r`) against human-authored benchmark scores.
- **Provenance Tracking**: Explicitly separates `human_authored_benchmark` records from synthetic/model-generated evaluations.

## Quick Start
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e . pytest
pytest -v
PYTHONPATH=src python3 -m llm_eval_studio.cli --dataset data/sample_eval_dataset.json
```

## Limitations
- Groundedness uses lexical fact-overlap rather than full NLI cross-encoder inference unless paired with an external judge model.
- Not a replacement for human domain-expert review on nuanced reasoning tasks.

## Maintainer
- **Rayees Yousuf** — [GitHub](https://github.com/RayeesYousufGenAi) • [LinkedIn](https://linkedin.com/in/rayeesyousuf) • [Portfolio](https://rayeesyousuf.is-a.dev)
- License: MIT
