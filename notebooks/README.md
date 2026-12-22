# Notebooks

Exploration only. Anything that affects results (loading, validation,
features, models, evaluation, policy) must live in `src/` with tests;
notebooks call that code, they do not contain the only copy of it.

Planned:
- `01_data_validation.ipynb` — schema, rates by arm, covariate balance
  (Checkpoint 1 gate, backed by `src/data/`).
