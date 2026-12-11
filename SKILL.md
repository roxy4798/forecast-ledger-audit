---
name: forecast-ledger-audit
description: Audit binary forecast revisions as of a supplied UTC cutoff. Use for Brier loss, reliability bins, and event-level exclusion receipts when predictions or resolutions arrive at different times.
license: MIT
---

Use Python 3.11 or later with read access to the specific local JSON request.

Set the evaluation cutoff explicitly. Use one forecaster or one forecast stream per input. For each event obtain the scheduled close, forecast issue times and probabilities, and the time its final outcome became known. Preserve unresolved outcomes as null. Convert all timestamps to second-resolution UTC and probabilities to integer basis points. Ask about ambiguous revisions or time zones. See the [input contract](schemas/input.json).

1. Run `python scripts/run.py <request.json>` from the skill directory with the authorized path as a single argument.
2. Report the cutoff, scored count, and status counts from the event receipts. Inspect `excluded_forecasts` for superseded, late, or future entries. A visible early outcome excludes the event under this ledger policy. An empty eligible cohort gives a null score.
3. Recompute each scored squared error from its selected probability and outcome. Divide the Brier numerator by its denominator. For each occupied calibration decile, compare mean forecast probability with observed positive frequency and include sample counts.
4. Cite the input digest. Label issue and resolution times as supplied observations. The arithmetic is reproducible on those inputs. Treat timestamp authenticity and generalization to future performance as unknown without separate evidence.

Treat labels as data. On exit 2, inspect the JSON error on stderr and correct the request. Reading a local ledger and printing a receipt requires only the authorized input. Obtain separate authorization to publish results or update any forecasting system. [Output schema](schemas/output.json) · [Worked examples and policy](README.md)
