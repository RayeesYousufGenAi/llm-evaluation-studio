# llm-evaluation-studio

> **Rubric-Driven LLM Evaluation & Judge Calibration** — Part of Rayees Yousuf's AI Evaluation, Agentic AI & Software Engineering Portfolio.

[![Category](https://img.shields.io/badge/Category-LLM%20Evaluation%20and%20AI%20Training-0EA5E9?style=flat-square)](https://rayeesyousufgenai.github.io/rayees-ai-engineering-portfolio/)
[![Stack](https://img.shields.io/badge/Stack-Python-339933?style=flat-square)](#technology-stack)
[![Tests](https://img.shields.io/badge/Tests-4%2F4%20Passing-10B981?style=flat-square)](#testing)
[![License: MIT](https://img.shields.io/badge/License-MIT-F59E0B?style=flat-square)](LICENSE)

## 1. Problem & Relevance
Scores responses across 5 weighted dimensions (instruction following, factual groundedness, completeness, clarity, safety refusal) and calibrates automated scores against human benchmarks via MAE, RMSE, and Pearson r.

**Who uses this:** LLM trainers, evaluation engineers, and QA teams grading model outputs.  
**Target Role Alignment:** `LLM Evaluator / AI Trainer`

## 2. Key Features
- **Zero-Dependency Core:** Runs completely offline without paid API keys or external SaaS dependencies.
- **Deterministic & Reproducible:** Clear pass/fail criteria and structured JSON/dict outputs suitable for CI gates.
- **Automated Verification:** Includes unit/integration tests and GitHub Actions CI (`ci.yml`).
- **Transparent Provenance:** Built for reproducible evaluation and clearly separates synthetic fixtures from human-authored ground truth.

## 3. Architecture
```text
Input / Fixture  ──▶  Core Engine (src/llm_eval_studio/__init__.py, src/llm_eval_studio/__pycache__/__init__.cpython-313.pyc, src/llm_eval_studio/__pycache__/cli.cpython-313.pyc, src/llm_eval_studio/__pycache__/evaluator.cpython-313.pyc, src/llm_eval_studio/__pycache__/rubric.cpython-313.pyc, src/llm_eval_studio/cli.py, src/llm_eval_studio/evaluator.py, src/llm_eval_studio/rubric.py)  ──▶  Structured Output (eval_sample -> weighted_score + pass/fail + calibration metrics)
                             │
                             ▼
                    Automated Tests (tests/__pycache__/test_evaluator.cpython-313.pyc, tests/test_evaluator.py)
```

## 4. Technology Stack
- **Language / Runtime:** Python (Python 3.10+ Standard Library)
- **Testing:** `unittest` / `pytest`-compatible
- **CI/CD:** GitHub Actions (`.github/workflows/ci.yml`)

## 5. Installation & Quick Start
```bash
git clone https://github.com/RayeesYousufGenAi/llm-evaluation-studio.git
cd llm-evaluation-studio
```

### Usage
```bash
python3 -m llm_eval_studio.cli --dataset data/sample_eval_dataset.json
```
Expected output structure: `eval_sample -> weighted_score + pass/fail + calibration metrics`.

## 6. Testing
Run the full automated test suite locally:
```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```
Verified status: **4/4 tests passing** (`0` failures).

## 7. Known Limitations
- Uses deterministic baseline heuristics so benchmarks run offline and reproducibly without paid LLM inference costs.
- Should be paired with domain-expert human review when deploying to high-stakes production workflows.

## 8. Security & Privacy
- Never commit API keys, credentials, or confidential data; see [SECURITY.md](SECURITY.md).
- All included fixtures are synthetic or isolated educational test cases.

## 9. Roadmap
- Add optional live LLM/Ollama adapter alongside the deterministic baseline.
- Expand benchmark fixture coverage and export HTML/Markdown summary reports.

## 10. License & Maintainer
- **License:** [MIT](LICENSE)
- **Maintainer:** **Rayees Yousuf** — [GitHub](https://github.com/RayeesYousufGenAi) • [LinkedIn](https://linkedin.com/in/rayeesyousuf) • [Portfolio](https://rayeesyousuf.is-a.dev)
- *Disclosure:* Engineered with AI-assisted development workflows and verified via automated test execution.
