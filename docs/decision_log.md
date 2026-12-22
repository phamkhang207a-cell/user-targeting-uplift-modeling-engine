# Decision Log

One entry per major decision: decision, rationale, rejected alternatives,
evidence, consequences, and what would trigger a revisit.

## 0001 — Dataset, treatment, outcome (2026-12-22)

- **Decision:** Criteo Uplift; treatment = `treatment` (randomized ad
  eligibility); primary outcome = `visit`; 2M-row stratified working sample.
- **Rationale:** Large randomized trials give Qini/AUUC and uplift@k enough
  statistical power to compare policies; `visit` is far less sparse than
  `conversion`, so evaluation is not dominated by a handful of positives.
- **Rejected:** Hillstrom (64k rows, three arms, noisy uplift evaluation;
  better business story but weaker evidence). Using `exposure` as treatment
  (post-assignment, breaks randomization). `conversion` as primary outcome
  (too sparse for stable policy comparison at this sample size).
- **Consequences:** Anonymized features limit business interpretation;
  monetary results can only be simulated scenarios, not real ROI.
- **Revisit if:** schema validation fails, balance checks show the sample is
  not comparable across arms, or compute limits force a smaller sample.

## 0002 — Interface and scope (2026-12-22)

- **Decision:** FastAPI scoring + batch scoring + Docker; at most two uplift
  learners (X-Learner, DR-Learner); no Streamlit dashboard in scope.
- **Rationale:** The project must prove an ML system, not a dashboard. Two
  learners are enough to compare approaches honestly within the timebox.
- **Rejected:** S/T/X-Learner trio and retention/churn framing from the
  original scaffold (mismatched with Criteo advertising data); ROI claims
  (no observed monetary value per visit).
- **Consequences:** Demo is an API and reports, not a visual dashboard.
- **Revisit if:** core checkpoints finish early with time to spare.
