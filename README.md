# User Targeting & Uplift Modeling Engine

> **Stop asking "who will visit?" Start asking "whose visit is caused by the ad?"**

An end-to-end DS/AI engineering project that estimates the **incremental effect of advertising eligibility** and turns uplift scores into a budget-constrained targeting policy. The system is evaluated on randomized data with uplift-specific metrics — not accuracy, not ROC-AUC, and not invented ROI.

## Problem

An advertiser cannot target everyone. Ranking users by predicted visit probability wastes budget on users who would visit anyway and misses users whose behavior can actually be changed. This project ranks users by estimated uplift,

```text
uplift(x) = P(visit = 1 | treatment = 1, x) - P(visit = 1 | treatment = 0, x)
```

then selects whom to target under explicit budget scenarios.

## Locked scope (Checkpoint 1)

- **Dataset:** Criteo Uplift Prediction Dataset (randomized advertising incrementality trials).
- **Unit:** one user.
- **Treatment:** `treatment` — randomized eligibility for advertising. `exposure` is **not** the treatment: it occurs after assignment and using it as treatment would break the randomized comparison.
- **Primary outcome:** `visit`. `conversion` is reserved for secondary analysis and must not replace the primary outcome after seeing results.
- **Features:** anonymized pre-treatment features `f0`–`f11` only. `exposure`, `visit`, and `conversion` are forbidden as features.
- **Models:** at most two uplift learners (planned: X-Learner and DR-Learner) with a shared base estimator, compared against simple targeting baselines.
- **Baselines:** random targeting, visit-probability targeting, and target-everyone.
- **Evaluation:** covariate balance, ATE, Qini curve / AUUC, uplift@k, incremental visits by budget, and uncertainty intervals on a held-out randomized test set.
- **Decision layer:** budget-constrained policy simulation. Because a visit has no observed monetary value in this dataset, any monetary result is a **simulated value under stated assumptions**, never reported as real profit or ROI.
- **Interface:** FastAPI scoring service (planned) plus batch scoring, packaged with Docker.

Full definitions, leakage rules, and validity limits live in [`docs/data_contract.md`](docs/data_contract.md). Decisions and rejected alternatives live in [`docs/decision_log.md`](docs/decision_log.md).

## Roadmap

- [x] Repository scaffolding
- [x] Checkpoint 1 — dataset, treatment, and outcome locked (Criteo, `treatment` → `visit`)
- [ ] Checkpoint 1 gate — data downloaded, schema/checksum recorded, balance and leakage checks passed
- [ ] Checkpoint 2 — baselines and evaluation frame (Qini/AUUC, uplift@k, incremental visits)
- [ ] Checkpoint 3 — X-Learner and DR-Learner on held-out randomized data
- [ ] Checkpoint 4 — budget policy, FastAPI/batch scoring, Docker, tests, decision log
- [ ] Checkpoint 5 — model/policy cards and A/B test plan (randomization unit, primary metric, guardrails, MDE, sample size)

## Project status

Early stage. The data contract and repository scaffold are in place; **no model has been trained and no performance metric is claimed yet**. Metrics will only appear here after a reproducible experiment produced them.

## Structure

```text
configs/        experiment and data-contract configuration
data/           data notes only; raw/processed data is never committed
docs/           data contract, decision log, executive summary
notebooks/      exploration only; production logic belongs in src/
reports/        figures and result tables produced by experiments
src/data/       loading and validation
src/features/   feature pipeline
src/models/     uplift learners
src/evaluation/ Qini/AUUC, uplift@k, policy simulation
src/app/        FastAPI scoring service
tests/          unit and contract tests
```

## Run the scaffold

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m pytest
uvicorn src.app.main:app --reload   # health endpoint only, until Checkpoint 4
```

Data is not included. See [`data/README.md`](data/README.md) for source, license, and placement instructions.

## Data attribution

Criteo Uplift Prediction Dataset, Criteo AI Lab, licensed under CC BY-NC-SA 4.0. Dataset page: https://ailab.criteo.com/criteo-uplift-prediction-dataset/
