# User Targeting & Uplift Modeling Engine

Causal inference system for retention/marketing targeting: estimate incremental treatment effect (uplift) instead of churn probability alone, so budget goes to Persuadables and avoids Sure Things, Lost Causes and Sleeping Dogs.

> Status: scaffolding / checkpoint 1 (problem definition + dataset choice). No results yet — metrics will be added only after real experiments.

## Planned approach
- RCT-style A/B data (treatment vs control), covariate balance check
- Meta-learners: S-Learner, T-Learner, X-Learner (CausalML/EconML), LightGBM base estimator, Optuna tuning
- Evaluation: Qini curve/score, cumulative uplift curve (not ROC-AUC/accuracy)
- ROI simulation: net profit vs mass-send and churn-probability heuristics
- Streamlit dashboard for threshold/ROI exploration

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
