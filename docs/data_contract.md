# Data Contract — Criteo Uplift (Checkpoint 1)

Status: locked 2026-12-22. Changing treatment, primary outcome, or feature
rules after seeing model results requires a new entry in `decision_log.md`.

## Source

- Dataset: Criteo Uplift Prediction Dataset, Criteo AI Lab.
- Page: https://ailab.criteo.com/criteo-uplift-prediction-dataset/
- License: CC BY-NC-SA 4.0 (attribution, non-commercial, share-alike).
- Construction: assembled from randomized advertising incrementality trials in
  which a random part of the population was prevented from being targeted.
- Exact release, download date, row count, and SHA-256 checksum must be
  recorded in `data/README.md` at download time. They are intentionally not
  pre-filled: an unverified checksum is worse than none.

## Unit, treatment, outcome

| Item | Definition |
|---|---|
| Unit of analysis | One user (one row) |
| Treatment | `treatment` = 1 if randomized as eligible for advertising, 0 if held out |
| Primary outcome | `visit` (binary) |
| Secondary outcome | `conversion` (binary), analysis only |
| Features | `f0`–`f11`, anonymized, assumed pre-treatment |
| Forbidden as features | `treatment`, `exposure`, `visit`, `conversion` |

`exposure` records whether an ad was actually shown. It is post-assignment:
conditioning on it destroys the randomized comparison (selection bias), so it
is never used as the treatment and never used as a feature. The estimand is
the intention-to-treat effect of advertising eligibility on visits.

## Sampling and splitting

- Working sample: 2,000,000 rows, stratified by `treatment` × `visit`,
  seed from `configs/config.yaml`. Full-data runs remain possible by setting
  `sample_size: null`.
- Split: 20% held-out test (locked until final evaluation); of the remainder,
  20% validation for model/policy selection; the rest is training data.
- All splits stratified by `treatment` × `visit`.

## Validation gate (must pass before modeling)

1. Schema matches exactly: `f0`–`f11`, `treatment`, `exposure`, `visit`,
   `conversion`. Any mismatch stops the pipeline — do not silently adapt.
2. `treatment`, `exposure`, `visit`, `conversion` are binary; no missing
   values in treatment/outcome; feature missingness reported per column.
3. Treatment rate and visit rate reported overall and by arm; ATE with a
   confidence interval.
4. Covariate balance: standardized mean differences for `f0`–`f11` between
   arms, reported before any modeling.
5. No forbidden column reaches the feature matrix (enforced by tests).

## Validity limits — read before claiming anything

- Features are anonymized: their timing cannot be independently audited, so
  "pre-treatment" is an assumption inherited from the dataset design, and
  feature-level business interpretation is not possible.
- The dataset was non-uniformly sub-sampled for privacy so the original
  incrementality level cannot be deduced; absolute effect sizes are benchmark
  quantities, not estimates of a real campaign's lift.
- A visit has no observed monetary value. Monetary outputs are simulated
  scenarios under stated cost/value assumptions, never real profit or ROI.
- Offline uplift evaluation ranks policies under the historical randomized
  assignment; it does not replace a live A/B test of the final policy.
