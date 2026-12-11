# Candidate selection

Decision record, 12 December 2026. Scores express editorial judgments made during discovery. They measure neither market share nor verified product performance. The candidate pool spans research verification, decision support, evaluation, data quality, handoffs and workflow planning. The evidence and selection assumptions are documented in [the landscape review](landscape.md).

Each criterion receives 1 through 5 points. A 1 indicates a major obstacle, 3 indicates a workable approach with material constraints and 5 indicates a strong fit. The total is the unweighted sum, with a maximum of 60. Tied totals share rank. Selection took the five highest totals. The nearest excluded candidate scores 47 against a cutoff of 54. Each final total could change if the project prioritized a single audience, changed the weights or took a different view of demand.

| Criterion | How to judge a high score |
| --- | --- |
| Originality | A distinct user-facing operation within the sampled tools |
| Usefulness | A clear decision or error that the tool can directly affect |
| Technical depth | A meaningful algorithm with independently checkable outcomes |
| Adoption potential | Inputs available in multiple disciplines without a vendor account |
| Market gap | A cumbersome existing workflow or handoff |
| Feasibility | A contained implementation with reproducible fixtures |
| Reliability | Clear behavior both for indeterminate cases and valid cases |
| Interoperability | Plain data with no framework-specific session requirement |
| Security | Little privilege or data access beyond a supplied document |
| Maintainability | Stable concepts and few external moving parts |
| Differentiation | A concrete demonstration comparing against the obvious baseline |
| Contribution potential | Outsiders can add realistic cases and verify outcomes locally |

| Candidate | Originality | Usefulness | Technical depth | Adoption potential | Market gap | Feasibility | Reliability | Interoperability | Security | Maintainability | Differentiation | Contribution potential | Total | Main consideration |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| weight-witness | 4 | 5 | 5 | 4 | 4 | 5 | 5 | 5 | 5 | 5 | 4 | 5 | 56 | Exact minimum pairwise margin under a bounded weight simplex yields a replayable counterexample. |
| handoff-impact | 4 | 5 | 4 | 4 | 4 | 5 | 5 | 5 | 5 | 5 | 4 | 5 | 55 | Dependency chains expose precisely which conclusions need a human recheck after evidence changes. |
| quote-anchor-audit | 4 | 5 | 4 | 4 | 4 | 5 | 5 | 5 | 5 | 5 | 4 | 5 | 55 | Quote presence is decidable across revisions and existing selectors give a close baseline. |
| forecast-ledger-audit | 4 | 5 | 4 | 4 | 4 | 4 | 5 | 5 | 5 | 5 | 4 | 5 | 54 | Timestamp and resolution eligibility checks can prevent hindsight entering simple calibration summaries. |
| mix-shift-audit | 4 | 5 | 4 | 4 | 4 | 4 | 5 | 5 | 5 | 5 | 4 | 5 | 54 | Matched subgroup rates allow a reader to replay a pooled-rate reversal and inspect a fixed-mix comparison. |
| citation-date-check | 3 | 5 | 3 | 4 | 3 | 5 | 4 | 4 | 5 | 4 | 3 | 4 | 47 | Checking dates is tractable but the document date has several possible meanings. |
| duplicate-source-map | 4 | 5 | 4 | 4 | 4 | 4 | 3 | 4 | 5 | 3 | 3 | 4 | 47 | Syndication can share wording without shared editorial origin. |
| evidence-budget-packer | 3 | 5 | 4 | 4 | 3 | 4 | 4 | 4 | 5 | 4 | 3 | 4 | 47 | Knapsack inputs are portable but evidence utility is hard to quantify. |
| dataset-split-overlap | 3 | 5 | 3 | 4 | 3 | 4 | 4 | 4 | 5 | 4 | 3 | 4 | 46 | Exact duplicate checks are practical while near-duplicate thresholds vary by corpus. |
| rubric-disagreement | 3 | 5 | 4 | 4 | 3 | 4 | 4 | 4 | 5 | 3 | 3 | 4 | 46 | Rater matrices are portable but established agreement packages cover core metrics. |
| sampling-coverage | 3 | 5 | 3 | 4 | 3 | 4 | 4 | 4 | 5 | 4 | 3 | 4 | 46 | Target population and inclusion probabilities need explicit domain knowledge. |
| test-selection-budget | 3 | 5 | 4 | 4 | 3 | 4 | 4 | 4 | 5 | 3 | 3 | 4 | 46 | Coverage relations support a baseline but moving code decays the mapping. |
| contract-diff-impact | 3 | 5 | 3 | 4 | 3 | 4 | 4 | 4 | 5 | 3 | 3 | 4 | 45 | Schema comparisons have mature alternatives and dynamic client behavior complicates impact. |
| manifest-drift-report | 2 | 5 | 3 | 4 | 2 | 5 | 5 | 4 | 5 | 4 | 3 | 3 | 45 | Hash manifests already have mature reproducible verification tools. |
| redaction-parity | 4 | 5 | 3 | 4 | 3 | 4 | 3 | 4 | 4 | 4 | 3 | 4 | 45 | Residual disclosure is hard to estimate from local mask comparisons. |
| time-budget-planner | 3 | 5 | 3 | 4 | 3 | 4 | 4 | 4 | 5 | 3 | 3 | 4 | 45 | Durations are easy to schedule but hard to elicit accurately. |
| unit-reconciler | 3 | 5 | 3 | 4 | 2 | 4 | 4 | 4 | 5 | 4 | 3 | 4 | 45 | Unit libraries already convert quantities and conversion errors require contextual review. |
| knowledge-expiry | 3 | 4 | 3 | 4 | 3 | 4 | 4 | 4 | 5 | 4 | 3 | 3 | 44 | Age is easy to measure but weak evidence of substantive staleness. |
| timeline-aligner | 3 | 5 | 3 | 4 | 3 | 4 | 3 | 4 | 5 | 4 | 3 | 3 | 44 | Multiple clocks need trustworthy synchronization events before delay estimates are credible. |
| translation-invariants | 3 | 5 | 3 | 4 | 3 | 4 | 3 | 4 | 5 | 4 | 3 | 3 | 44 | Numbers and placeholders are checkable but meaning and morphology are not. |
| consent-scope-check | 4 | 5 | 4 | 4 | 3 | 3 | 2 | 3 | 4 | 4 | 4 | 3 | 43 | Consent and jurisdiction make inferred purpose compatibility difficult to verify. |
| method-choice-audit | 3 | 5 | 4 | 4 | 3 | 3 | 4 | 4 | 4 | 3 | 3 | 3 | 43 | Replaying preprocessing pipelines adds dependencies and dataset exposure. |
| benchmark-contamination | 4 | 5 | 4 | 4 | 3 | 3 | 2 | 3 | 4 | 3 | 4 | 3 | 42 | Unseen training corpora prevent comprehensive negative findings. |
| claim-qualifier-check | 4 | 5 | 4 | 4 | 3 | 3 | 2 | 3 | 4 | 3 | 4 | 3 | 42 | Negation and hedging across languages make dependable matching difficult. |
| currency-vintage-check | 3 | 5 | 3 | 4 | 3 | 3 | 4 | 3 | 4 | 3 | 3 | 4 | 42 | Cross-currency reproducibility requires licensed or supplied historical rates. |
| policy-conflict-map | 4 | 5 | 4 | 4 | 3 | 3 | 2 | 3 | 4 | 3 | 4 | 3 | 42 | Natural-language rule exceptions require interpretation and independent verification. |
| prompt-cost-envelope | 3 | 4 | 3 | 4 | 3 | 3 | 4 | 4 | 5 | 3 | 3 | 3 | 42 | Changing model catalogs and tokenizer differences increase maintenance. |
| tool-output-normalizer | 2 | 4 | 3 | 4 | 2 | 4 | 4 | 4 | 5 | 4 | 3 | 3 | 42 | Wrapper schemas are easy to build but generic normalization loses meaning. |
| meeting-action-proof | 3 | 4 | 3 | 4 | 3 | 3 | 3 | 4 | 4 | 3 | 3 | 3 | 40 | Speaker identity, indirect assent and noisy transcripts make ownership uncertain. |
| workflow-replay | 3 | 5 | 4 | 4 | 2 | 3 | 3 | 3 | 4 | 3 | 3 | 3 | 40 | Side effects invalidate blind replay across environments. |

Recompute by summing the twelve integers before Total in each row and sorting in descending order. Candidate labels are working identifiers. These scores describe designs at selection time. Use each implementation's tests for release evidence.
