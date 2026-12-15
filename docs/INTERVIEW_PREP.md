# Interview Preparation — `llm-evaluation-studio`

- **Why it was built:** AI training platforms (Mercor, Outlier, Alignerr, DataAnnotation) require structured rubric evaluation, exact constraint verification, and calibration between automated judges and human raters.
- **Architecture:** Modular Python package (`rubric.py` -> constraint & schema layer, `evaluator.py` -> dimension scoring & Pearson/MAE calibration, `cli.py` -> reproducible JSON report runner).
- **Key Design Decision:** Separating deterministic constraint checks (JSON, word count, forbidden phrases) from semantic groundedness ensures zero false positives on format failures and runs offline without API keys.
- **Common Interview Question:** *How do you validate an LLM-as-a-judge pipeline?* Measure MAE, RMSE, and Pearson/Spearman correlation on a held-out human-labeled set, inspect failure modes by category, and enforce hard gates on safety refusals.
