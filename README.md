# User Targeting & Uplift Modeling Engine

### Causal decision intelligence for customer retention

> **Stop asking “who will churn?” Start asking “who will change because we acted?”**

Every retention campaign faces the same expensive question: where does the next unit of budget actually create value? Most teams answer it with a churn model — a ranking of who is *likely to leave*. But risk is not responsiveness. A customer who would stay anyway does not need a discount. A customer who will leave regardless will not be saved by one. And some customers, contacted at the wrong moment, leave *because* they were contacted.

This project is building an open, reproducible **uplift modeling engine** that estimates the **incremental effect** of a retention or promotional intervention — so targeting decisions are driven by causal impact, not by risk alone, and every unit of budget goes where it can actually change the outcome.

## Why this matters

Uplift modeling splits the audience into four segments that a churn score cannot distinguish:

| Segment | Behavior | Right strategy |
|---|---|---|
| **Persuadables** | Stay only if treated | **Target them** — this is where budget creates value |
| **Sure Things** | Stay either way | Do not spend — the discount is pure margin loss |
| **Lost Causes** | Leave either way | Do not spend — no intervention will change the outcome |
| **Sleeping Dogs** | Leave *because* of the intervention | Actively avoid — contact destroys value |

The difference between targeting by churn probability and targeting by uplift is the difference between spending on the loudest risk and investing in the largest causal return.

## Vision

Causal targeting methods are standard practice inside large technology and retail companies, yet they remain surprisingly inaccessible outside them: scattered across papers, locked in internal platforms, and rarely demonstrated end to end with honest evaluation. This project aims to close that gap — an open reference implementation that learners, data scientists, and retention teams can inspect, run, critique, and adapt:

- **Reproducible by design** — versioned configuration, documented data assumptions, and experiments that can be re-run, not screenshots of results.
- **Honest evaluation** — uplift-specific metrics and profit simulation instead of accuracy theater; no metric appears in this repository until a real experiment produced it.
- **Built in the open** — design decisions, limitations, and negative results documented as the project grows, not hidden behind a polished final report.

## Planned approach

- **Data**: RCT-style A/B data (treatment vs. control) with covariate balance checks before any modeling.
- **Models**: meta-learners — S-Learner, T-Learner, X-Learner (CausalML/EconML) — with LightGBM base estimators and Optuna tuning.
- **Evaluation**: Qini curve/score and cumulative uplift curves. Not ROC-AUC, not accuracy — those measure the wrong question.
- **Decision layer**: ROI simulation comparing uplift targeting against mass-send and churn-probability heuristics, so the output is a budget decision, not just a score.
- **Interface**: Streamlit dashboard for threshold and ROI exploration.

## Roadmap

- [x] Repository scaffolding and project structure
- [ ] **Checkpoint 1 — problem definition and dataset selection** *(in progress)*
- [ ] Data engineering: loading, validation, balance diagnostics
- [ ] Baseline and meta-learner uplift models
- [ ] Evaluation: Qini analysis and ROI simulation
- [ ] Optimization: tuning and targeting policy refinement
- [ ] MLOps and deployment: packaged, testable, runnable pipeline
- [ ] Results storytelling: documented findings, limitations, and lessons

## Project status

This is an **early-stage open-source project**, recently made public and actively developed by its primary maintainer. It is currently at the problem-definition and dataset-selection stage; modeling has not started and no adoption or performance claims are made. The ambition is deliberate, and so is the transparency: progress, limitations, and results will be documented here as each milestone lands.

## Structure

```
configs/      experiment configuration
data/         data notes only; raw/processed data lives on Google Drive
docs/         executive summary and design notes
notebooks/    Colab notebooks (EDA, modeling)
reports/      figures and result tables
src/data/     loading and validation
src/features/ feature engineering
src/models/   meta-learners
src/evaluation/ Qini / uplift metrics, ROI
src/app/      Streamlit dashboard
tests/        smoke tests
```

## Run on Colab

1. Open `notebooks/00_colab_setup.ipynb`, mount Drive.
2. Install dependencies: `pip install -r requirements.txt`
3. Put datasets on Drive and point `configs/config.yaml` to that path. Do not commit data to Git.

## Contributing

Issues, questions, and pull requests are welcome — especially from practitioners who have shipped uplift models in production and know where the textbook story breaks. If you spot a methodological flaw, open an issue: catching leakage and faulty evaluation early is exactly what this project is for.
