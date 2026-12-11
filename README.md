# Forecast Ledger Audit

![Project mark](assets/mark.svg)

A project team may revise a forecast several times before a milestone closes. A retrospective export can include both a late revision and an outcome that was still unknown on the review date. This CLI reconstructs the eligible forecast for each event from the supplied ledger, scores binary outcomes, and shows which revision entered the score.

## Run locally

Use Python 3.11 or later. Extract or clone the complete repository into `forecast-ledger-audit`, open a terminal there, and run the commands below. The runtime uses only the standard library.

```sh
python scripts/run.py examples/release-review.json
python -m unittest discover -s tests
python benchmarks/run.py
```

To invoke it from an agent, place the directory in the host's skill location and give it a local Python runner. The [entry point](SKILL.md) explains how to interpret receipts. A successful execution emits JSON to stdout. Invalid inputs yield exit 2 and a JSON error on stderr.

| Fixture | Use case | Expected observation |
| --- | --- | --- |
| [delivery.json](examples/delivery.json) | Score one 80% delivery prediction that resolved positively. | Brier loss is 0.04. |
| [release-review.json](examples/release-review.json) | Review a milestone with a revised forecast and two pending events. | The 75% revision enters the score. Brier loss is 0.0625. |
| [retrospective.json](examples/retrospective.json) | Examine early disclosure, a post-close update, and future information. | Cutover uses 60%, while the early queue outcome is flagged and the close-time audit prediction is excluded. |

## Selection and replay

The input contains a UTC cutoff, event definitions, and forecast revisions. Times use whole seconds ending in Z. Use one forecast stream per ledger and a unique revision time per event. Probabilities are integer basis points from 0 to 10,000. An outcome supplies its binary value and the first time it was known. Only the caller can attest to this history. [Input schema](schemas/input.json)

The engine validates all records, then groups revisions by event. It counts revisions after the cutoff first, then revisions at or after scheduled close. It selects the latest remaining revision. A visible outcome recorded before close marks the entire event as an early resolution. An event with no eligible revision receives its own status. For other events, the clock distinguishes a pending close from a closed event awaiting an outcome. Scoring requires a known outcome by the cutoff and a closed event. Each event contributes at most once.

Every scored row includes the selected issue time, probability, outcome, and squared-error numerator. The mean binary Brier loss equals `sum((probability_bps - 10000 × outcome)²) / (100000000 × scored_count)`. Zero denotes a perfect score. Empty cohorts return null. Each occupied decile groups probabilities in a half-open interval of width 0.1, with 1.0 assigned to the final bin. Compute its mean forecast as `probability_sum_bps / (10000 × count)` and its observed frequency as `positives / count`. Small bins carry considerable sampling uncertainty. The receipt includes a digest of the original file bytes. [Output schema](schemas/output.json)

## Comparison and scope

Scikit-learn provides Brier loss and reliability diagrams for paired observations. Metaculus defines scoring for its forecasting platform. This skill supplies the preceding cohort reconstruction for locally held binary forecast ledgers and exports exact totals and revision-level provenance for the selected forecast. Its fixed last-before-close policy suits teams with a common scheduled close rule. [Scikit-learn calibration](https://scikit-learn.org/stable/modules/calibration.html) · [Metaculus scoring](https://www.metaculus.com/help/scores-faq/)

Use separate ledgers for multiple forecasters. The event roster and scheduled closes are treated as fixed metadata supplied for the entire snapshot. The receipt may identify events that did not yet have forecasts at the cutoff. Forecasts with ambiguous same-time revisions are rejected. Corrected or retracted historical outcomes, sliding forecast horizons and time-weighted scores require a different ledger model. These fixtures provide no estimate of real-world forecasting skill.

## Evaluation and security

The three authored fixtures with explicit expected outcomes contain eight events. The engine reproduced the expected inclusion and selected probability/outcome pairs for 8/8 events and the exact aggregate squared error for all three batches. A retrospective baseline that took the latest available forecast for every resolved event agreed on 3/8 event selections. Nine unit and CLI tests passed locally, covering as-of leakage, bin boundaries, malformed data, deterministic replay and revision order. Reproduce with the commands above.

The bounded reader accepts one regular UTF-8 JSON file, up to 1 MiB, 1,000 events, and 5,000 revisions. It rejects duplicate keys, invalid dates, unknown references and ambiguous revisions. Keep inputs in an authorized directory. Event names, probabilities and outcomes appear in output. A hash can identify an input but cannot prove its historical authenticity. For contributions, include the smallest chronology that exhibits a disputed selection and the expected event receipt. See [CONTRIBUTING.md](CONTRIBUTING.md).

[Release checks](evaluations/release-checks.md) · [Independent review](evaluations/independent-review.md) · [Candidate selection](research/selection.md) · [Host compatibility](docs/compatibility.md)
