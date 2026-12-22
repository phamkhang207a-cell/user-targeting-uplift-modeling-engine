# Executive Summary

Status: Checkpoint 1 — data contract locked, no model trained yet.

This project estimates the incremental effect of advertising eligibility on
user visits using the randomized Criteo Uplift dataset, and converts uplift
scores into a budget-constrained targeting policy. It will be judged by
Qini/AUUC, uplift@k, and incremental visits against random, probability-based,
and target-everyone baselines on held-out randomized data.

No results are reported yet. Monetary figures, when they appear, will be
simulated scenarios under stated assumptions — a visit has no observed
monetary value in this dataset.

See `data_contract.md` for definitions and validity limits, and
`decision_log.md` for decisions and rejected alternatives.
